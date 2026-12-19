# Karnataka PGCET MCA — Prep Kit

A data-first preparation kit for the Karnataka PGCET **MCA** entrance exam, built from **five years of real papers (2022–2026)** and the official KEA answer keys.

Most PGCET advice is generic. This repo counts what the papers actually ask — section by section, topic by topic — and turns that into a study plan you can start today, pause for two weeks, and resume without losing your place.

**No dates. No fixed weekly timetable.** The plan runs on study blocks and exit tests, so it works whether you can study 30 minutes a day or 25 hours a week.

> Built from the 2022–2026 papers. The method and weights carry forward to the 2027 exam and later; re-run the analysis when KEA publishes a new paper.

---

## The exam at a glance

| Item | Detail |
|---|---|
| Questions | **100 MCQs** |
| Marks | **100** (1 mark each) |
| Time | **120 minutes** |
| Negative marking | **None** in 2024–2026 — attempt every question |
| Sections | Mathematics · Computer Awareness · Analytical Ability & Reasoning · General Awareness · General English |
| Mode | OMR in 2024–2026. KEA's syllabus PDF mentions online CBT — **verify in the 2027 bulletin**. |

Average pace: **72 seconds per question**.

---

## Where the marks are

| Section | 2024 | 2025 | 2026 | Avg | Share |
|---|---:|---:|---:|---:|---:|
| Mathematics | 25 | 25 | 30 | 26.7 | 27% |
| Computer Awareness | 20 | 23 | 25 | 22.7 | 23% |
| Reasoning + Quant | 19 | 18 | 15 | 17.3 | 17% |
| General Awareness | 20 | 19 | 20 | 19.7 | 20% |
| General English | 16 | 15 | 10 | 13.7 | 14% |

**Three findings that change how you should study:**

1. **Business/finance GA is the single largest topic in the exam — 12 marks per paper.** Bigger than any math topic. RBI/SEBI, IPO, P/E, bonds, GST, Porter's five forces, Tuckman, bootstrap, cabotage, business letters. It is not a current-affairs section.
2. **Reasoning + Arithmetic = 17 marks**, the same as the entire computer section — and faster to improve than math.
3. **Number systems and data representation = 38% of the computer section** (8.7 marks/paper). The easiest high-yield block in the exam.

Full topic tables: [`docs/topic-weights.md`](docs/topic-weights.md) · Raw counts: [`data/topic_tally_2024_2026.csv`](data/topic_tally_2024_2026.csv)

---

## Quick start

1. **Take a diagnostic.** Print or open `papers/PGCET-MCA-2024.pdf`, set a 120-minute timer, and attempt all 100 questions. Score with the **A1** column of `answer-keys/PGCET-MCA-2024-official-key.pdf`.
2. **Find your band** in [`docs/study-plan.md`](docs/study-plan.md#where-do-i-start). It tells you which stage to begin at.
3. **Pick a track** — Core (~120 hours), Standard (~250), or Full (~420) — based on how much time you realistically have.
4. **Log every session and mock.** Templates are in [`templates/`](templates/).

If you have less than 6 weeks, jump straight to the [4-week emergency plan](docs/study-plan.md#if-you-have-4-weeks).

---

## What's inside

```
.
├── papers/             5 real question papers (2022–2026)
├── answer-keys/        official KEA answer keys
├── syllabus/           MCA syllabus + information bulletins
├── docs/
│   ├── exam-pattern.md     verified pattern, old vs new
│   ├── topic-weights.md    real section and topic counts
│   ├── study-plan.md       block-based plan, no dates
│   ├── exam-day.md         3-pass strategy, OMR/CBT rules
│   └── resources.md        free material + official links
├── data/
│   ├── topic_tally_2024_2026.csv   hand-verified counts
│   ├── section_weights.csv         section table
│   ├── questions_v2.csv            all 460 questions, tagged
│   └── summary.json                parse report
├── templates/
│   ├── syllabus-checklist.csv      track every topic
│   ├── mock-tracker.csv            scores per section
│   ├── error-log.csv               3/7/21-day revision
│   └── session-log.csv             resume after any break
└── tools/
    ├── ocr_papers.py          PDF → text (RapidOCR)
    ├── analyze_papers.py      parse + auto-classify questions
    └── topic_weights.py       section/topic matrices
```

---

## The study plan

The plan is **progress-based, not calendar-based**. It has five stages, each with a concrete exit test. You move on when you pass the test, not when a week ends.

| Track | Total hours | Realistic pace | Target score |
|---|---:|---|---:|
| **Core** | ~120 | 6–10 hrs/week for 3 months | 65–75 |
| **Standard** | ~250 | 10–15 hrs/week for 4–5 months | 75–85 |
| **Full** | ~420 | 20+ hrs/week for 6 months | 85–90+ |

Read [`docs/study-plan.md`](docs/study-plan.md) for the stage breakdown, session templates for 30/60/120/240-minute blocks, and the resume-after-a-break rule.

---

## Papers and keys

| Year | Questions | Pattern | Paper | Key column |
|---|---:|---|---|---|
| 2026 | 100 | 1 mark each | `papers/PGCET-MCA-2026.pdf` | A1 |
| 2025 | 100 | 1 mark each | `papers/PGCET-MCA-2025.pdf` | A1 |
| 2024 | 100 | 1 mark each | `papers/PGCET-MCA-2024.pdf` | A1 |
| 2023 | 80 | Part A 60×1, Part B 20×2 | `papers/PGCET-MCA-2023.pdf` | A1 |
| 2022 | 80 | Part A 60×1, Part B 20×2 | `papers/PGCET-MCA-2022.pdf` | B1 |

Match the version code printed at the top-right of the paper to the same column in the key. The 2022 paper is a scanned mirror and carries some pencil marks from a previous candidate — ignore them on your first attempt.

---

## Tools

Only needed if you want to re-run or extend the analysis. The PDFs are already parsed into `data/questions_v2.csv`.

```bash
cd tools
pip install -r requirements.txt

python ocr_papers.py        # PDFs -> ocr/ (113 pages, cached)
python analyze_papers.py    # ocr/ -> data/questions_v2.csv
python topic_weights.py     # section/topic matrices
```

Requires Python 3.10+ and ~4 GB RAM for OCR. `ocr/` is generated locally and not committed.

---

## Contributing

Corrections and new-year papers are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md). The most useful contributions are:

- a new paper + official key when KEA publishes it,
- fixing a wrong topic tag in `data/topic_tally_2024_2026.csv`,
- improving the parser for a badly scanned page.

---

## Disclaimer

This is an unofficial study resource. It is **not affiliated with KEA** or the Government of Karnataka. Question papers and answer keys belong to KEA and are reproduced here for study and practice; see [`NOTICE.md`](NOTICE.md) for attribution and takedown contact.

Always verify the exam date, mode and syllabus in the official 2027 Information Bulletin before relying on any detail here.
