<div align="center">

<img src="assets/banner.svg" alt="Karnataka PGCET MCA Prep Kit — built from 2022–2026 question papers" width="100%">

<br>

[![100 questions](https://img.shields.io/badge/QUESTIONS-100-4F46E5?style=for-the-badge)](#exam-at-a-glance)
[![100 marks](https://img.shields.io/badge/MARKS-100-2563EB?style=for-the-badge)](#exam-at-a-glance)
[![120 minutes](https://img.shields.io/badge/TIME-120_MIN-0891B2?style=for-the-badge)](#exam-at-a-glance)
[![No negative marking](https://img.shields.io/badge/NEGATIVE_MARKING-NONE-16A34A?style=for-the-badge)](#exam-at-a-glance)
[![Papers 2022–2026](https://img.shields.io/badge/PAPERS-2022%E2%80%932026-EA580C?style=for-the-badge)](#papers-and-keys)
[![MIT License](https://img.shields.io/badge/LICENSE-MIT-64748B?style=for-the-badge)](LICENSE)
[![Live page](https://img.shields.io/badge/LANDING_PAGE-OPEN-4F46E5?style=for-the-badge)](https://yousufaiml.github.io/karnataka-pgcet-mca-prep/)

**Stop studying generic advice. Study what the actual papers ask.**

A data-first prep kit for the **Karnataka PGCET MCA** exam, built from **five years of real papers (2022–2026)** and the official KEA answer keys.

<p>
  <a href="#where-the-marks-are"><b>📊 Where the marks are</b></a> &nbsp;·&nbsp;
  <a href="#exam-at-a-glance"><b>🎯 Exam at a glance</b></a> &nbsp;·&nbsp;
  <a href="#quick-start"><b>🚀 Quick start</b></a> &nbsp;·&nbsp;
  <a href="#study-plan"><b>🗺️ Study plan</b></a> &nbsp;·&nbsp;
  <a href="docs/roadmap.html"><b>🧭 PGCET vs NIMCET roadmap</b></a> &nbsp;·&nbsp;
  <a href="#omr-practice-sheet"><b>🖊️ OMR sheet</b></a> &nbsp;·&nbsp;
  <a href="#papers-and-keys"><b>📄 Papers &amp; keys</b></a>
</p>

</div>

> [!TIP]
> **No dates. No fixed weekly timetable.** The plan runs on **study blocks + exit tests** — it works whether you can study 30 minutes a day or 25 hours a week. Pause for two weeks and resume without losing your place.

*Built from the 2022–2026 papers. The method and weights carry forward to the 2027 exam and later; re-run the analysis when KEA publishes a new paper.*

---

## Where the marks are

Most PGCET advice is generic. This repo counts what the papers actually ask — section by section, topic by topic — and turns it into a study plan you can start today, pause for two weeks, and resume without losing your place.

<img src="assets/section-weights.svg" alt="Bar chart: average marks per paper 2024–2026 — Mathematics 26.7, Computer Awareness 22.7, General Awareness 19.7, Analytical Ability 17.3, General English 13.7" width="100%">

| Section | 2024 | 2025 | 2026 | Avg / paper | Share |
|---|---:|---:|---:|---:|---:|
| 🧮 Mathematics | 25 | 25 | 30 | **26.7** | 27% |
| 💻 Computer Awareness | 20 | 23 | 25 | **22.7** | 23% |
| 🧩 Analytical Ability (Reasoning + Quant) | 19 | 18 | 15 | **17.3** | 17% |
| 🌍 General Awareness | 20 | 19 | 20 | **19.7** | 20% |
| ✍️ General English | 16 | 15 | 10 | **13.7** | 14% |
| **Total** | **100** | **100** | **100** | **100** | **100%*** |

<sub>* Shares are rounded, so the column adds to 101%. Full topic breakdown: [`docs/topic-weights.md`](docs/topic-weights.md) · raw counts: [`data/topic_tally_2024_2026.csv`](data/topic_tally_2024_2026.csv)</sub>

### Three findings that change how you study

| # | Finding | What to do |
|:---:|---|---|
| 1 | **Business/finance GA is the single largest topic — 12 marks per paper.** Bigger than any math topic: RBI/SEBI, IPO, P/E, bonds, GST, Porter's five forces, Tuckman, bootstrap, cabotage, business letters. | It is **not** a current-affairs section. Twenty minutes a day on the business page beats an extra hour of calculus. |
| 2 | **Reasoning + Arithmetic = 17.3 marks** — more than all of General English (13.7) and close to the entire Computer Awareness section (22.7). | It is faster to improve than mathematics — do not skip it. |
| 3 | **Number systems & data representation = 38% of Computer** (8.7 marks/paper). | Master conversions, complements and codes first — the easiest full-marks block in the exam. |

---

## Exam at a glance

| Item | Detail |
|---|---|
| 📝 **Questions** | **100 MCQs** |
| 💯 **Marks** | **100** — 1 mark each |
| ⏱️ **Time** | **120 minutes** — average pace **72 seconds per question** |
| 🚫 **Negative marking** | **No** — printed in the 2025 and 2026 booklets ("There is no negative valuation") and in both the 2025 and 2026 Information Bulletins. The 2024 booklet prints 100 marks for 100 questions and omits the line. |
| 📚 **Sections** | Mathematics · Computer Awareness · Analytical Ability & Reasoning · General Awareness · General English |
| 🖊️ **Mode** | OMR in 2024–2026 (papers and both bulletins). KEA's MCA syllabus PDFs mention online CBT — **verify in the 2027 bulletin**. |

> [!IMPORTANT]
> **2026 had two surprises — don't assume anything about 2027.** The 2026 Information Bulletin printed **24-05-2026** for MCA, but the exam was held on **14-06-2026**. And the 2026 booklet cover prints "Subject: GENERAL KNOWLEDGE" with code `MTA26614` — it is still the MCA paper. Confirm the date, time and mode on the latest KEA bulletin and your hall ticket. Full details: [`docs/exam-pattern.md`](docs/exam-pattern.md).

---

## Quick start

| Step | What to do | Open |
|:---:|---|---|
| **1** | **Take the diagnostic.** Print the [practice OMR sheet](templates/PGCET-MCA-OMR-100Q-practice.pdf) and the 2024 paper, set a **120-minute timer**, attempt all 100 questions. Score with the **A1** column of the 2024 key. | [`OMR sheet`](templates/PGCET-MCA-OMR-100Q-practice.pdf) · [`2024 paper`](papers/PGCET-MCA-2024.pdf) · [`2024 key`](answer-keys/PGCET-MCA-2024-official-key.pdf) |
| **2** | **Find your starting stage** from your score band. | [`Where do I start?`](docs/study-plan.md#where-do-i-start) |
| **3** | **Pick a track** — Core, Standard or Full — and log every session + mock. | [`Study plan`](docs/study-plan.md) · [`templates/`](templates/) |

> [!TIP]
> **Less than 6 weeks left?** Jump straight to the [4-week emergency plan](docs/study-plan.md#if-you-have-4-weeks).

---

## Study plan

**Progress-based, not calendar-based.** Five stages. Each has a concrete **exit test** — move on when you pass it, not when a week ends. Life interrupts? Pause and continue from your current stage.

| Track | Total hours | Realistic pace | Target score |
|---|---:|---|---:|
| 🟢 **Core** | ~120 | 6–8 hrs/week for 4 months, or 30–60 min/day for 6 months | 65–75 |
| 🔵 **Standard** | ~250 | 10–15 hrs/week for 4–5 months | 75–85 |
| 🟣 **Full** | ~420 | 20+ hrs/week for 5–6 months | 85–90+ |

Not sure? Pick **Standard** — you can stop early or add hours later.

📖 **[Full study plan →](docs/study-plan.md)** — stage breakdown, session templates for 30 / 60 / 120 / 240-minute blocks, and the resume-after-a-break rule.

⚡ **[Exam-day strategy →](docs/exam-day.md)** — 3-pass method, OMR rules and the last-10-minutes checklist.

---

## What's inside

| Folder | What you get |
|---|---|
| 📄 [`papers/`](papers/) | 5 real question papers (2022–2026) |
| 🔑 [`answer-keys/`](answer-keys/) | Official KEA answer keys + the 2026 revised-key corrigendum |
| 📚 [`syllabus/`](syllabus/) | MCA syllabi + 2025 and 2026 Information Bulletins |
| 🧭 [`docs/`](docs/) | 🌐 [Landing page](https://yousufaiml.github.io/karnataka-pgcet-mca-prep/) · [PGCET vs NIMCET roadmap](docs/roadmap.html) · [Community tips](docs/community-tips.md) · [Exam pattern](docs/exam-pattern.md) · [Topic weights](docs/topic-weights.md) · [Study plan](docs/study-plan.md) · [Exam-day strategy](docs/exam-day.md) · [Free resources](docs/resources.md) |
| 📊 [`data/`](data/) | [Per-question tags](data/question_topics_2024_2026.csv) (source of truth) · [Topic tally](data/topic_tally_2024_2026.csv) · [Section weights](data/section_weights.csv) · [All 460 questions](data/questions_v2.csv) · [Data notes](data/README.md) |
| 📋 [`templates/`](templates/) | [Practice OMR sheet](templates/PGCET-MCA-OMR-100Q-practice.pdf) (100 Q, A4, print at 100%) · [Syllabus checklist](templates/syllabus-checklist.csv) · [Mock tracker](templates/mock-tracker.csv) · [Error log](templates/error-log.csv) · [Session log](templates/session-log.csv) |
| 🛠️ [`tools/`](tools/) | OCR, parser, rough auto weights, [`make_omr.py`](tools/make_omr.py) (rebuilds the OMR sheet) and [`verify_tally.py`](tools/verify_tally.py) |

<details>
<summary><b>📁 Full file tree</b></summary>

```text
.
├── assets/             banner + section-weight chart (SVG)
├── papers/             5 real question papers (2022–2026)
├── answer-keys/        official KEA answer keys (+ 2026 revised-key corrigendum)
├── syllabus/           MCA syllabus + information bulletins
├── docs/
│   ├── index.html          GitHub Pages landing page (yousufaiml.github.io/karnataka-pgcet-mca-prep)
│   ├── roadmap.html        interactive PGCET vs NIMCET roadmap, route picker and checklist
│   ├── community-tips.md   rank holder advice with context, credit and paper fact-checks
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
│   ├── PGCET-MCA-OMR-100Q-practice.pdf  KEA-style practice OMR — 100 Q, A4, print at 100%
│   ├── syllabus-checklist.csv      broad syllabus checklist — includes some subtopics not asked in 2024–26
│   ├── mock-tracker.csv            scores per section
│   ├── error-log.csv               3/7/21-day revision
│   └── session-log.csv             resume after any break
└── tools/
    ├── make_omr.py            builds templates/PGCET-MCA-OMR-100Q-practice.pdf (PyMuPDF only)
    ├── ocr_papers.py          PDF → text (RapidOCR)
    ├── analyze_papers.py      parse + auto-classify questions
    ├── topic_weights.py       section/topic matrices (auto)
    └── verify_tally.py        checks the per-question tags, count tables and docs tables against each other
```

</details>

> [!NOTE]
> `data/questions_v2.csv` is raw OCR — use it to search question text, not for counts. `templates/syllabus-checklist.csv` is a **broad syllabus superset** that includes some subtopics not asked in 2024–2026 (deadlock, paging, keys/normalization, URL/HTTP, seating arrangement, binomial probability, power set, direct/indirect speech, satellites & missiles) — keep those low priority.

---

## Papers and keys

| Year | Questions | Pattern | Paper | Key column | Key |
|---:|---:|---|---|:---:|---|
| **2026** | 100 | 1 mark each | [`PGCET-MCA-2026.pdf`](papers/PGCET-MCA-2026.pdf) | A1 | [`official`](answer-keys/PGCET-MCA-2026-official-key.pdf) · [`revised corrigendum`](answer-keys/PGCET-MCA-2026-revised-key.pdf) |
| **2025** | 100 | 1 mark each | [`PGCET-MCA-2025.pdf`](papers/PGCET-MCA-2025.pdf) | A1 | [`official`](answer-keys/PGCET-MCA-2025-official-key.pdf) |
| **2024** | 100 | 1 mark each | [`PGCET-MCA-2024.pdf`](papers/PGCET-MCA-2024.pdf) | A1 | [`official`](answer-keys/PGCET-MCA-2024-official-key.pdf) |
| **2023** | 80 | Part A 60×1, Part B 20×2 | [`PGCET-MCA-2023.pdf`](papers/PGCET-MCA-2023.pdf) | A1 | [`official`](answer-keys/PGCET-MCA-2023-official-key.pdf) |
| **2022** | 80 | Part A 60×1, Part B 20×2 | [`PGCET-MCA-2022.pdf`](papers/PGCET-MCA-2022.pdf) | B1 | [`official`](answer-keys/PGCET-MCA-2022-official-key.pdf) |

> [!IMPORTANT]
> **2026 revised key (18-06-2026):** the 2026 official key here is KEA's main key dated 15-06-2026. KEA then issued a revised-key corrigendum for five questions in the **A1** column — **Q15 → GRACE (was 2) · Q36 → 3 (was 1) · Q77 → 2 (was 1) · Q84 → GRACE (was 3) · Q88 → GRACE (was 4)**. All other A1 answers are unchanged. The corrigendum is [`answer-keys/PGCET-MCA-2026-revised-key.pdf`](answer-keys/PGCET-MCA-2026-revised-key.pdf) (Kannada). The 2024 and 2025 key files match KEA's revised-key uploads.

Match the version code printed at the top-right of the paper to the same column in the key. The 2022 paper is a scanned mirror and carries some pencil marks from a previous candidate — ignore them on your first attempt.

---

## OMR practice sheet

**[Print the KEA-style practice OMR sheet →](templates/PGCET-MCA-OMR-100Q-practice.pdf)** — one A4 page, built from the OMR description in the 2025–2026 Information Bulletins and the 2026 MCA booklet cover. It is not a generic UPSC-style sheet: the fields and labels match what the PGCET papers and keys actually use.

| Field on the sheet | What to enter | Where it comes from |
|---|---|---|
| **Register Number (PGCET No.)** | 9 boxes + `0–9` circles to shade | 2026 booklet cover ("MENTION YOUR REGISTER NUMBER" row has 9 boxes) |
| **Version Code** | Shade **A1 / B1 / C1 / D1** — copy the code printed on the paper cover | 2026 booklet + official answer-key columns |
| **Booklet Serial Number** | 6 boxes + `0–9` circles (e.g. `203445` on the 2026 cover) | 2026 booklet cover |
| **Subject** | **MCA**, pre-marked | Bulletin: "the space meant for the subject would have been pre-marked" |
| **Answers** | 100 questions × 4 bubbles numbered **1–4** | The paper's options are `(1)`–`(4)`, not A–D — see the 2026 booklet "correct method" diagram |

**How to use it**

1. Print at **100% / actual size**, A4 portrait, **single-sided**. Black & white is fine. Print one test copy and check that all four black corner squares are visible.
2. Before starting the mock, write and shade your 9-digit register number, copy the 6-digit serial from the paper cover, and shade the version code. **The downloaded 2024–2026 papers are A1** (2022 is B1) — shade that code and score with the same column of the key.
3. Use a **blue or black ballpoint pen** only. Fill **one block of 10 answers, then check the question numbers** before moving on.
4. Attempt all 100 — there is no negative marking in 2025 and 2026. Never leave a blank, and never double-mark: multiple marks on one question get no marks.
5. Print a **fresh sheet for every full mock and section test**, and keep used sheets to re-check against the key.

<sub>This is an **unofficial practice replica** (clearly labelled, no KEA emblems or logos), not an official answer sheet. The real OMR is a two-sheet carbon set and the invigilator returns the bottom replica; this single sheet trains the same fields and marking habits. Rebuild it with `python tools/make_omr.py`.</sub>

---

## What is verified — and what is not

| Type | In this repo | Trust level |
|---|---|---|
| ✅ **Official KEA documents** | `papers/`, `answer-keys/`, `syllabus/` | Real KEA files, unmodified* |
| 📊 **Topic counts** | [`data/question_topics_2024_2026.csv`](data/question_topics_2024_2026.csv) + the tables in [`docs/topic-weights.md`](docs/topic-weights.md) | Counted question by question from the papers — **not official KEA statistics** |
| 🧭 **Estimates** | Study hours, score bands, targets, expected 2027 ranges | Planning judgment — not data |
| 🖊️ **OMR practice sheet** | [`templates/PGCET-MCA-OMR-100Q-practice.pdf`](templates/PGCET-MCA-OMR-100Q-practice.pdf) | Unofficial replica — fields from the 2025–2026 bulletins and 2026 booklet cover, not a KEA file |
| ❌ **Not here** | Cutoffs, ranks, seat matrices, fees, counselling dates | Not collected — verify on KEA's website |

<sub>* Two documented mirror exceptions: the 2022 paper is a scanned mirror (its key is official), and the 2026–27 syllabus is a third-party mirror (watermarked `studyriserr.com`). See [`NOTICE.md`](NOTICE.md).</sub>

> [!NOTE]
> **How this repo was made:** compiled **with AI assistance** by reading the actual KEA PDFs. Every count traces to a question number in [`data/question_topics_2024_2026.csv`](data/question_topics_2024_2026.csv) and is checked by [`tools/verify_tally.py`](tools/verify_tally.py). Pattern facts come from the paper covers/booklets, the keys and the 2025–2026 Information Bulletins. Topic labels are judgment calls — method and edge cases are in [`data/README.md`](data/README.md).

---

## Tools — re-run the analysis

<details>
<summary><b>Click to expand commands</b> — only needed if you want to re-run or extend the analysis</summary>

The PDFs are already parsed into `data/questions_v2.csv`. From the repo root:

```bash
cd tools
pip install -r requirements.txt

python ocr_papers.py        # PDFs -> ocr/ (113 pages, cached)
python analyze_papers.py    # ocr/ -> data/questions_v2.csv
python topic_weights.py     # rough auto-classified section/topic matrices
python make_omr.py          # rebuild templates/PGCET-MCA-OMR-100Q-practice.pdf
```

To verify the per-question topic data (standard library only):

```bash
python tools/verify_tally.py   # OK: 300 questions, all topic counts and section totals reconcile.
```

Requires Python 3.10+ and ~4 GB RAM for OCR. `ocr/` is generated locally and not committed.

</details>

---

## Contributing

Corrections and new-year papers are welcome — see [`CONTRIBUTING.md`](CONTRIBUTING.md). Most useful:

- a new paper + official key when KEA publishes it,
- fixing a wrong topic tag in [`data/question_topics_2024_2026.csv`](data/question_topics_2024_2026.csv) (then run `python tools/verify_tally.py`),
- improving the parser for a badly scanned page.

---

## Disclaimer

This is an unofficial study resource. It is **not affiliated with KEA** or the Government of Karnataka. Question papers and answer keys belong to KEA and are reproduced here for study and practice; see [`NOTICE.md`](NOTICE.md) for attribution and takedown contact.

Always verify the exam date, mode and syllabus in the official **2027 Information Bulletin** before relying on any detail here.

---

**Maintained by Mohammed Yousuf** — [LinkedIn](https://www.linkedin.com/in/yousufaiml) · [GitHub](https://github.com/YousufAIML)
