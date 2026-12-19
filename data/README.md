# Data — what is official, what is counted, what is estimated

Nothing here is invented: no synthetic questions and no made-up statistics. This repository was compiled **with AI assistance** by reading the actual KEA PDFs. Official files are unmodified KEA sources; the topic tags and counts come from a question-by-question reading of the 2024–2026 papers; study hours, score bands and 2027 ranges are estimates. This page separates them so you know how far to trust each one.

| Kind | Where | Status |
|---|---|---|
| Official KEA documents | `papers/`, `answer-keys/`, `syllabus/` | Real KEA files, unmodified (two documented mirror exceptions) |
| Per-question counts | `data/question_topics_2024_2026.csv` + the summary tables | AI-assisted reading, checked question by question against the papers. **Not official KEA statistics** |
| Estimates | Study hours, score bands, targets, 2027 ranges in `docs/` | Planning judgment — not data |

> **How far to trust it:** the official files and pattern facts can be checked directly in the PDFs; the topic tags are a judgment call (see the edge cases below); the estimates are advice, not measurements. AI can make mistakes — every tag is stored per question so anyone can audit it, and `tools/verify_tally.py` checks that the tables agree. Check a few tags yourself against the paper before relying on a close call.

---

## Files in this folder

| File | Rows | What it is | How it was produced |
|---|---:|---|---|
| `question_topics_2024_2026.csv` | 300 | **Source of truth:** one row per question: `year,qno,section,topic` | Each 2024–2026 question was read from the PDF and assigned a section and a topic (AI-assisted; spot-check it against the paper) |
| `topic_tally_2024_2026.csv` | 32 (27 topics + 5 section `TOTAL` rows) | Counts per section/topic/year, 3-paper total, average per paper | Rolled up from the per-question file; checked by `tools/verify_tally.py` |
| `section_weights.csv` | 6 (5 sections + `Total`) | Section totals per year, 3-year average, share | Rolled up from the per-question file; checked by `tools/verify_tally.py` |
| `questions_v2.csv` | 460 | Raw OCR text of all 2022–2026 questions (`year,qno,category,subcategory,text`) | `tools/ocr_papers.py` + `tools/analyze_papers.py` |
| `summary.json` | — | Parse report: questions parsed per year, missing numbers, rough auto-category counts | `tools/analyze_papers.py` |

**About `questions_v2.csv`:** it is for searching question text only. The OCR is raw and occasionally garbled or merged across questions (for example, 2026 Q5 begins with leftover text from Q3). Its `category` and `subcategory` columns are rough keyword guesses from the automatic classifier — **they are not the topic tags** and they disagree a lot (the classifier puts 2026 Computer at 12 questions; the verified count is 25). Use `question_topics_2024_2026.csv` for any count.

Only 2024–2026 are tagged question by question (300 questions). 2022 and 2023 are 80-question papers (Part A 60 × 1 mark, Part B 20 × 2 marks) and are kept for practice only.

---

## Sources of the official documents

| File(s) | Origin | Notes |
|---|---|---|
| `papers/PGCET-MCA-2023.pdf`, `2024`, `2025`, `2026` | KEA website | Official booklets. The 2024–2026 papers are 100 Q × 1 mark; 2023 is the old 80-Q pattern |
| `papers/PGCET-MCA-2022.pdf` | Scanned mirror (Collegedunia) | KEA does not list the 2022 MCA paper on its public archive. Version B1; may contain pencil marks from a previous candidate |
| `answer-keys/PGCET-MCA-2022-official-key.pdf` | KEA website | Official; column B1 matches the 2022 paper |
| `answer-keys/PGCET-MCA-2023-official-key.pdf` | KEA website | Official; column A1 |
| `answer-keys/PGCET-MCA-2024-official-key.pdf` | KEA website | Matches KEA's **revised** key upload (file hash equal); column A1 |
| `answer-keys/PGCET-MCA-2025-official-key.pdf` | KEA website | Matches KEA's **revised** key upload (file hash equal); column A1 |
| `answer-keys/PGCET-MCA-2026-official-key.pdf` | KEA website | Matches KEA's key dated 15-06-2026; column A1 |
| `answer-keys/PGCET-MCA-2026-revised-key.pdf` | KEA website | Corrigendum dated 18-06-2026 listing five changed questions (see below) |
| `syllabus/PGCET-2025-Information-Bulletin.pdf` | KEA website | File hash matches KEA's upload. p.11 schedule, p.5 no negative marking, p.27 100 Q / 100 marks / 150 min / OMR |
| `syllabus/PGCET-2026-Information-Bulletin.pdf` | KEA website | Published 30-03-2026. p.8 no negative marking, p.16 OMR, p.32 100 marks / 100 questions. Its printed MCA date (24-05-2026) was later superseded — exam held 14-06-2026 |
| `syllabus/PGCET-2025-MCA-Syllabus-Official.pdf` | KEA website | File hash matches KEA's upload; "PGCET: 2025 – 26" |
| `syllabus/PGCET-2026-MCA-Syllabus.pdf` | **Third-party mirror** (`studyriserr.com`) | "PGCET: 2026 – 27". Text is identical to the 2025–26 file except the year and the watermark; treat as unofficial |
| `syllabus/PGCET-MCA-Syllabus.pdf` | Old 2018 syllabus scan | Historical only (80-Q pattern at that time) |

### 2026 revised key — A1 column

KEA's original 2026 key (15-06-2026) is the full 100-answer table. The corrigendum (18-06-2026) changes five questions. For the **A1** version:

| Question | Original key | Revised key |
|---:|---:|---|
| 15 | 2 | **GRACE** |
| 36 | 1 | **3** |
| 77 | 1 | **2** |
| 84 | 3 | **GRACE** |
| 88 | 4 | **GRACE** |

All other A1 answers are unchanged. The original values above were read from the 15-06-2026 key; the revised values from the 18-06-2026 corrigendum.

### What the covers and booklets actually print

| Year | Date | Time | Max marks | Answering time | Version | Notes |
|---|---|---|---:|---|---|---|
| 2024 | 04-08-2024 | 10:30 am – 12:30 pm | 100 | 120 min (total 150) | A1 | 100 Q × 4 options; no negative-marking line printed |
| 2025 | 22-06-2025 | 10:30 am – 12:30 pm | 100 | 120 min | A1 | Subject code CMM22625; "There is no negative valuation" |
| 2026 | 14-06-2026 | 2:30 pm – 4:30 pm | 100 | 120 min (total 150) | A1 | "There is no negative valuation." Cover prints "Subject: GENERAL KNOWLEDGE" / code MTA26614 (content is MCA) |

2026 key title: "Key answer for PGCET-2026 (MCA) Exam - Held on 14.06.2026".

Syllabus note: the 2025–26 and 2026–27 syllabus PDFs both say "Number of MCQ questions for PGCET is 100. Each question carry one mark" and "Examination mode: Online (computer Based Test)" — yet the actual 2024–2026 exams were OMR. Treat the mode as unconfirmed for 2027.

---

## Known edge cases and judgment calls

KEA publishes no topic-wise weightage. Every tag in `question_topics_2024_2026.csv` is a judgment made while reading the papers (with AI assistance) about what a question primarily tests. The cases below are the ones where another tagger could reasonably choose differently.

- **Sections follow the printed blocks in the paper.** A question stays in the block where it was printed, even if its topic belongs to another subject:
  - 2024 Q1 ("information system") is printed in the Computer block → `COMPUTER / DBMS`.
  - 2025 Q43 (probability distribution P(x)) is printed in the Computer block → `COMPUTER / Probability (inside this block)`.
  - 2026 Q17 (adding two binary numbers) is printed in the Math block → `MATH / Number systems (binary)`.
- **Reasoning formats:** 2025 Q49–50 are data-sufficiency-format items (blood relations and coding) → counted under Reasoning.
- **English:**
  - 2024 Q44, 2025 Q90 and 2026 Q100 are all "arrange the sentences into a logical order / passage" questions → `Comprehension & ordering`. (2026 Q100 was initially tagged Grammar and corrected so all three years use the same rule.)
  - 2024 Q45 (jumbled parts of one sentence) → `Grammar & Usage`.
  - Fill-in-the-blank items straddle grammar and vocabulary (2024 Q47 confusable words; 2025 Q89 word choice; 2026 Q93 vocabulary in context). Moving any one of them between Grammar and Vocabulary changes those two rows by 1 question but not the English total.
- **General Awareness labels:**
  - `Business Finance Industry & Management` includes business communication (business letters), economic systems, finance, management models and entrepreneurship — 61% of GA.
  - 2026 Q84 matches government project names (Nanna Bhoomi, e-Kshana, Kaveri, Shakti scheme) with years → counted under `Polity & Governance` even though Shakti is a welfare scheme rather than an e-governance project.
  - 2026 Q87 (Vandana Shiva / Flavia Agnes, gender issues) → `Culture & History`.
- **Probability forms:** 2024 Q98 is a conditional-probability question (faulty design / house collapse) and 2024 Q99 is a binomial-tail computation ("probability that out of 10 persons aged 60, at least 7 live to 70", p = 0.65) — both counted under `MATH / Probability & Counting`, even though the word "binomial" is never printed in Q99.
- **One topic per question.** A question that could fit two topics is counted once under the topic it mainly tests.
- **Rounding.** Averages are `total ÷ 3` rounded to 1 decimal; shares are the average marks per paper (out of 100). So columns can add to 99–101% (section shares add to 101%).
- **2022–2023 are excluded from weights.** Their 80-question pattern gave 2 marks to Part B questions; the 2024–2026 mix is different.

---

## What is NOT in this repo (and should not be treated as verified)

- **Official topic weights.** KEA has never published them; everything in `docs/topic-weights.md` is our count of the actual 2024–2026 questions.
- **Cutoffs, ranks, seat matrices, fees, counselling or registration dates.** These were not collected here; anything you hear about them outside this repo (coaching sites, YouTube, Telegram) is third-party and should be checked on KEA's website.
- **Study hours, stage splits, score bands, targets and "expected 2027 ranges".** These are planning estimates in `docs/study-plan.md` and `docs/exam-pattern.md`, not measured outcomes or KEA announcements.
- **Current affairs notes.** The GA section in 2024–2026 was business/finance/management-heavy and not a current-affairs paper.

---

## Check it yourself

From the repo root:

```bash
python tools/verify_tally.py
```

Expected output starts with:

```text
OK: 300 questions, all topic counts and section totals reconcile.
OK: 25 topic rows in docs/topic-weights.md match the tally.
```

The script (standard library only) checks that:

1. `question_topics_2024_2026.csv` has exactly Q1–Q100 for each of 2024, 2025 and 2026 (300 rows, no gaps or duplicates).
2. Every cell of `topic_tally_2024_2026.csv` equals the number of matching rows in `question_topics_2024_2026.csv`.
3. Each tally row's 3-paper total and average are arithmetically consistent.
4. `section_weights.csv` matches the per-question file and the tally's `TOTAL` rows.
5. Every topic row and year count in the tables in `docs/topic-weights.md` matches the tally, and each table adds up to its section total.

To check a single tag manually: open `papers/PGCET-MCA-<year>.pdf`, pick a question number, find its row in `question_topics_2024_2026.csv`, and compare the topic to what the question asks.

To fix a tag: edit the row in `question_topics_2024_2026.csv`, update `topic_tally_2024_2026.csv` (and `docs/topic-weights.md`), then run the verifier again. The verifier will point out every table that still disagrees.

## Adding a new year

The verifier is written for 2024–2026 and checks 300 rows, so adding 2027 means:

1. Add the official paper and key to `papers/` and `answer-keys/`.
2. Read the 100 questions and append 100 rows (`2027,...`) to `question_topics_2024_2026.csv` (or rename the file and update the script).
3. Recompute the tally and section weights, and update the `YEARS` list and expected row count in `tools/verify_tally.py` plus the tables in `docs/topic-weights.md`.
4. Run `python tools/verify_tally.py`; it will tell you which tables still need updating.
