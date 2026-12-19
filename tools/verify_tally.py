"""Cross-check the hand-verified tally and the docs against the per-question topic file.

data/question_topics_2024_2026.csv  ->  one row per question (year, qno, section, topic)
data/topic_tally_2024_2026.csv      ->  the summary counts used by the docs
data/section_weights.csv            ->  the section-level summary
docs/topic-weights.md               ->  the topic and section tables readers use

Exit code 0 if everything reconciles, 1 otherwise.
"""
import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
TOPIC_DOC = ROOT / "docs" / "topic-weights.md"
YEARS = ["2024", "2025", "2026"]

SECTION_MAP = {
    "Mathematics": "MATH",
    "Computer Awareness": "COMPUTER",
    "Analytical Ability (Reasoning + Quant)": "APTITUDE",
    "General Awareness": "GA",
    "General English": "ENGLISH",
}

DOC_HEADINGS = [
    ("## Mathematics", "MATH"),
    ("## Computer Awareness", "COMPUTER"),
    ("## General Awareness", "GA"),
    ("## General English", "ENGLISH"),
]


def load(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def parse_doc_tables(path):
    """Return {(section_code, topic): (2024, 2025, 2026, total)} from docs/topic-weights.md."""
    rows = {}
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("## "):
            current = None
            for prefix, code in DOC_HEADINGS:
                if s.startswith(prefix):
                    current = code
            continue
        if not current or not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) < 5:
            continue
        topic = cells[0].replace("**", "").strip()
        if topic in ("", "Topic", "Area", "Total") or set(topic) <= set("-: "):
            continue
        try:
            nums = tuple(int(c.replace("*", "")) for c in cells[1:5])
        except ValueError:
            raise SystemExit(
                f"Unparseable row in docs/topic-weights.md under {current}: {line!r}"
            )
        rows[(current, topic)] = nums
    return rows


def main():
    qrows = load(DATA / "question_topics_2024_2026.csv")
    tally = load(DATA / "topic_tally_2024_2026.csv")
    sections = load(DATA / "section_weights.csv")
    errors = []

    # 1. Coverage: 100 questions per year, no duplicates.
    for y in YEARS:
        qs = sorted(int(r["qno"]) for r in qrows if r["year"] == y)
        if qs != list(range(1, 101)):
            errors.append(f"{y}: question coverage is not 1..100")
    if len(qrows) != 300:
        errors.append(f"expected 300 rows, found {len(qrows)}")

    # 2. Tally per (section, topic, year) must match the per-question file.
    got = Counter((r["section"], r["topic"], r["year"]) for r in qrows)
    seen = set()
    for r in tally:
        if r["topic"] == "TOTAL":
            continue
        for y in YEARS:
            key = (r["section"], r["topic"], y)
            seen.add(key)
            want = int(r[y])
            have = got.get(key, 0)
            if want != have:
                errors.append(f"{y} {r['section']} / {r['topic']}: tally={want} but questions={have}")
    for key, n in got.items():
        if key not in seen:
            errors.append(f"question topic not present in tally: {key} ({n})")

    # 3. Each tally row's total and average must be internally consistent.
    for r in tally:
        ys = [int(r[y]) for y in YEARS]
        tot = int(r["total_3_papers"])
        avg = float(r["avg_per_paper"])
        if tot != sum(ys):
            errors.append(f"{r['section']} / {r['topic']}: total={tot} but years sum to {sum(ys)}")
        if abs(avg - round(tot / 3, 1)) > 1e-9:
            errors.append(
                f"{r['section']} / {r['topic']}: avg={avg} but {tot}/3 rounds to {round(tot / 3, 1)}"
            )

    # 4. Section totals must match section_weights.csv (counts, average and share).
    sec_got = Counter((r["section"], r["year"]) for r in qrows)
    sec_totals = {r["section"]: r for r in tally if r["topic"] == "TOTAL"}
    for r in sections:
        if r["section"] == "Total":
            continue
        name = r["section"]
        key = SECTION_MAP.get(name)
        if not key:
            errors.append(f"section_weights.csv: unknown section name {name!r}")
            continue
        for y in YEARS:
            if int(r[y]) != sec_got.get((key, y), 0):
                errors.append(
                    f"{y} section {name}: weights={r[y]} but questions={sec_got.get((key, y), 0)}"
                )
            if key in sec_totals and int(r[y]) != int(sec_totals[key][y]):
                errors.append(
                    f"{y} section {name}: weights={r[y]} but tally TOTAL={sec_totals[key][y]}"
                )
        tot = int(r["total_3yr"])
        avg = float(r["avg_per_paper"])
        share = float(r["share_pct"])
        if tot != sum(int(r[y]) for y in YEARS):
            errors.append(f"section {name}: total_3yr={tot} does not equal the year sum")
        if abs(avg - round(tot / 3, 1)) > 1e-9:
            errors.append(
                f"section {name}: avg_per_paper={avg} but {tot}/3 rounds to {round(tot / 3, 1)}"
            )
        if abs(share - avg) > 1e-9:
            errors.append(f"section {name}: share_pct={share} differs from avg_per_paper={avg}")

    # 5. The topic tables in docs/topic-weights.md must match the tally exactly.
    if not TOPIC_DOC.exists():
        errors.append(f"missing {TOPIC_DOC.relative_to(ROOT)}")
        doc_rows = {}
    else:
        doc_rows = parse_doc_tables(TOPIC_DOC)
    tally_map = {
        (r["section"], r["topic"]): tuple(int(r[c]) for c in ("2024", "2025", "2026", "total_3_papers"))
        for r in tally
        if r["topic"] != "TOTAL"
    }
    for key, want in tally_map.items():
        if key[0] == "APTITUDE":
            continue  # the doc splits aptitude into Reasoning and Arithmetic subtypes
        have = doc_rows.get(key)
        if have != want:
            errors.append(f"docs/topic-weights.md {key[0]} / {key[1]}: doc={have} but tally={want}")
    for key in doc_rows:
        if key not in tally_map:
            errors.append(f"docs/topic-weights.md row not in tally: {key}")

    # 6. Section topic rows in the doc must add up to the tally TOTAL row.
    for sec in ("MATH", "COMPUTER", "GA", "ENGLISH"):
        doc_sum = tuple(sum(v[i] for (s, _), v in doc_rows.items() if s == sec) for i in range(4))
        t = sec_totals.get(sec)
        want = tuple(int(t[c]) for c in ("2024", "2025", "2026", "total_3_papers")) if t else None
        if doc_sum != want:
            errors.append(
                f"docs/topic-weights.md {sec} topic rows sum to {doc_sum} but TOTAL row is {want}"
            )

    if errors:
        print("MISMATCHES:")
        for e in errors:
            print(" -", e)
        raise SystemExit(1)

    print("OK: 300 questions, all topic counts and section totals reconcile.")
    print(f"OK: {len(doc_rows)} topic rows in docs/topic-weights.md match the tally.")
    for s in ["MATH", "COMPUTER", "APTITUDE", "GA", "ENGLISH"]:
        print(f"  {s:9}", {y: sec_got[(s, y)] for y in YEARS})


if __name__ == "__main__":
    main()
