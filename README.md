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
| Negative marking | **No** — printed in the 2025 and 2026 booklets ("There is no negative valuation") and in the 2025 and 2026 Information Bulletins. The 2024 booklet prints 100 marks for 100 questions and omits the line. |
| Sections | Mathematics · Computer Awareness · Analytical Ability & Reasoning · General Awareness · General English |
| Mode | OMR in 2024–2026 (papers and both bulletins). KEA's MCA syllabus PDFs mention online CBT — **verify in the 2027 bulletin**. |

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

Shares are rounded, so the column adds to 101%.

**Three findings that change how you should study:**

1. **Business/finance GA is the single largest topic in the exam — 12 marks per paper.** Bigger than any math topic. RBI/SEBI, IPO, P/E, bonds, GST, Porter's five forces, Tuckman, bootstrap, cabotage, business letters. It is not a current-affairs section.
2. **Reasoning + Arithmetic = 17.3 marks** — more than all of General English (13.7) and close to the entire Computer Awareness section (22.7). It is also faster to improve than mathematics.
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
├── answer-keys/        official KEA answer keys (+ 2026 revised-key corrigendum)
├── syllabus/           MCA syllabus + information bulletins
├── docs/
│   ├── exam-pattern.md     verified pattern, old vs new
│   ├── topic-weights.md    real section and topic counts
│   ├── study-plan.md       block-based plan, no dates
│   ├── exam-day.md         3-pass strategy, OMR/CBT rules
│   └── resources.md        free material + official links
├── data/
│   ├── README.md                       what is official, compiled vs estimated
│   ├── question_topics_2024_2026.csv  one row per question (year, qno, section, topic) — source of truth
│   ├── topic_tally_2024_2026.csv      counts summarised from the file above
│   ├── section_weights.csv            section table
│   ├── questions_v2.csv               all 460 questions parsed from OCR (text is raw OCR; auto-tags are rough)
│   └── summary.json                   parse report
├── templates/
│   ├── syllabus-checklist.csv      broad syllabus checklist — includes some subtopics not asked in 2024–26
│   ├── mock-tracker.csv            scores per section
│   ├── error-log.csv               3/7/21-day revision
│   └── session-log.csv             resume after any break
└── tools/
    ├── ocr_papers.py          PDF → text (RapidOCR)
    ├── analyze_papers.py      parse + auto-classify questions
    ├── topic_weights.py       section/topic matrices (auto)
    └── verify_tally.py        checks the per-question tags, count tables and docs tables against each other
```

### Data provenance — what is verified and what is not

- **How this was made:** compiled **with AI assistance** by reading the actual KEA PDFs. The official documents are unmodified KEA files; every count traces to a question number in `data/question_topics_2024_2026.csv` and is checked by `tools/verify_tally.py`; topic labels and all study-hour/score estimates are judgment calls, not KEA data.
- **Official KEA documents:** papers, answer keys, syllabi and bulletins are the real files, unmodified. Exceptions: the 2022 paper is a scanned mirror, and `syllabus/PGCET-2026-MCA-Syllabus.pdf` is a third-party mirror of the 2026–27 syllabus (watermarked `studyriserr.com`); see [`NOTICE.md`](NOTICE.md).
- **Pattern facts** (100 Q, 100 marks, 120 min, version codes, OMR mode, no negative valuation in 2025–26): read from the paper covers/booklets, the keys and the 2025–2026 Information Bulletins. Dates and mode can change after a bulletin — the 2026 bulletin's printed date was superseded; see [`docs/exam-pattern.md`](docs/exam-pattern.md).
- **Topic counts:** counted question by question from the 2024–2026 papers (AI-assisted reading). KEA does not publish topic weights, so these are not official statistics. Every question's assignment is in `data/question_topics_2024_2026.csv`; `python tools/verify_tally.py` confirms all tables reconcile. Topic labels are judgment calls — see [`data/README.md`](data/README.md) for the method and known edge cases.
- **Estimates, not data:** score bands, study-hour figures, targets, and stage hours in the study plan.
- **Cutoffs / seat numbers** discussed outside the repo come from third-party trackers, not KEA — verify during counselling.

---

## The study plan

The plan is **progress-based, not calendar-based**. It has five stages, each with a concrete exit test. You move on when you pass the test, not when a week ends.

| Track | Total hours | Realistic pace | Target score |
|---|---:|---|---:|
| **Core** | ~120 | 6–8 hrs/week for 4 months, or 30–60 min/day for 6 months | 65–75 |
| **Standard** | ~250 | 10–15 hrs/week for 4–5 months | 75–85 |
| **Full** | ~420 | 20+ hrs/week for 5–6 months | 85–90+ |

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

**2026 revised key (18-06-2026):** the 2026 key file here is KEA's main key dated 15-06-2026. KEA then issued a revised-key corrigendum for five questions: in the **A1** column, **Q15 → GRACE, Q36 → 3 (was 1), Q77 → 2 (was 1), Q84 → GRACE, Q88 → GRACE**; all other A1 answers are unchanged. The corrigendum is `answer-keys/PGCET-MCA-2026-revised-key.pdf` (Kannada). The 2024 and 2025 key files match KEA's revised-key uploads.

---

## Tools

Only needed if you want to re-run or extend the analysis. The PDFs are already parsed into `data/questions_v2.csv`.

```bash
cd tools
pip install -r requirements.txt

python ocr_papers.py        # PDFs -> ocr/ (113 pages, cached)
python analyze_papers.py    # ocr/ -> data/questions_v2.csv
python topic_weights.py     # rough auto-classified section/topic matrices
```

To verify the per-question topic data, run from the repo root (standard library only):

```bash
python tools/verify_tally.py   # OK: 300 questions, all topic counts and section totals reconcile.
```

Requires Python 3.10+ and ~4 GB RAM for OCR. `ocr/` is generated locally and not committed.

---

## Contributing

Corrections and new-year papers are welcome. See [`CONTRIBUTING.md`](CONTRIBUTING.md). The most useful contributions are:

- a new paper + official key when KEA publishes it,
- fixing a wrong topic tag in `data/question_topics_2024_2026.csv` (then run `python tools/verify_tally.py`),
- improving the parser for a badly scanned page.

---

## Disclaimer

This is an unofficial study resource. It is **not affiliated with KEA** or the Government of Karnataka. Question papers and answer keys belong to KEA and are reproduced here for study and practice; see [`NOTICE.md`](NOTICE.md) for attribution and takedown contact.

Always verify the exam date, mode and syllabus in the official 2027 Information Bulletin before relying on any detail here.
