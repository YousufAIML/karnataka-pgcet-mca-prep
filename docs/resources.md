# Resources and official links

Everything in this repo is enough for the analysis and the practice papers. The list below is for learning the concepts.

---

## Official sources — always check first

| What | Where |
|---|---|
| KEA PGCET page | `https://cetonline.karnataka.gov.in/kea/pgcet2026.aspx` (swap `2026` → `2027` when KEA announces) |
| KEA question-paper archive | `https://cetonline.karnataka.gov.in/kea/Qpaper.aspx` |
| KEA previous-year papers page | `https://cetonline.karnataka.gov.in/kea/QP2026.aspx` |
| 2025 Information Bulletin | `https://cetonline.karnataka.gov.in/keawebentry456/pgcet2025/PGCET_2025_Information_Bulletin_29042025english.pdf` |
| Official 2025–26 MCA syllabus PDF | `https://cetonline.karnataka.gov.in/keawebentry456/pgcet2025/12_MCAkannada.pdf` |

Local copies are in `syllabus/`.

**Practice OMR sheet (local, unofficial):** [`templates/PGCET-MCA-OMR-100Q-practice.pdf`](../templates/PGCET-MCA-OMR-100Q-practice.pdf) — A4 KEA-style sheet for full mocks and section tests (print at 100% / actual size, single-sided; rules and fields are in the [README](../README.md#omr-practice-sheet)). Rebuild it with `python tools/make_omr.py`.

**Before the exam, verify in the 2027 Information Bulletin:**

1. Exam date, time and reporting time.
2. Mode — OMR or computer-based.
3. Number of questions, marks, negative marking, duration.
4. Any syllabus change.
5. Admission rules, counselling schedule, eligibility.

> Note: `syllabus/PGCET-2026-MCA-Syllabus.pdf` (labelled "PGCET: 2026 – 27") was obtained from a third-party mirror (`studyriserr.com`), not directly from the KEA domain. Its text matches the official 2025–26 file on KEA's site (compared against it: only the year, the header/watermark and minor spacing differ). Both files print "Number of MCQ questions for PGCET is 100. Each question carry one mark" and "Examination mode: Online (computer Based Test)", even though the 2024–2026 papers were OMR. Treat the mode as unconfirmed until the 2027 bulletin.

---

## Free study material

### Mathematics (PUC level)

- **NCERT Class 11–12 Maths** or **Karnataka PUC Maths** — only these chapters:
  - Sets, relations and functions
  - Complex numbers and quadratic equations
  - Matrices and determinants
  - Binomial theorem
  - Sequences and series (AP/GP)
  - Straight lines, conic sections (circle, parabola, ellipse, hyperbola)
  - Limits and derivatives — *only if you have spare time; almost never asked*
  - Trigonometric functions, inverse trigonometric functions
  - Probability
  - Statistics
- **Boolean algebra** — any PUC Computer Science / Electronics textbook chapter on logic gates and Boolean laws.
- Practice: the 2022–2026 papers in `papers/` are the best question bank. Solve each math question twice, 3 and 21 days apart.

### Computer Awareness

No single syllabus textbook is needed. Use any standard "Computer Awareness" or "Computer Fundamentals" book (e.g. P.K. Sinha, *Computer Fundamentals*) and focus only on:

- Number systems and data representation
- Computer fundamentals (CPU, memory, I/O, languages, compiler)
- Operating systems
- DBMS basics
- Internet and web
- Security

### Quantitative aptitude and reasoning

Any standard book works — *Quantitative Aptitude* by R.S. Aggarwal or *How to Prepare for Quantitative Aptitude* by Arun Sharma, plus *A Modern Approach to Verbal & Non-Verbal Reasoning* by R.S. Aggarwal.

Practise only the types listed in `docs/topic-weights.md`: the PGCET set is narrower than bank-exam aptitude.

### General English

- Any grammar book — Wren & Martin, or a standard school grammar.
- Vocabulary: 10 new words a day (synonyms, antonyms, idioms, one-word substitution, spelling).
- Comprehension: one passage a day from a newspaper editorial or a school comprehension book.

### General Awareness

- Business/finance pages of a newspaper — 10–15 minutes is enough.
- RBI and SEBI "about us / functions" pages.
- Government scheme pages on `pib.gov.in` for e-governance and MSME schemes.
- Basic entrepreneurship and management terms — any startup/management primer.

Do **not** buy a current-affairs yearbook for this exam.

---

## How the analysis was produced (if you want to redo it)

1. `tools/ocr_papers.py` converts each PDF to text using RapidOCR (`ocr/`).
2. `tools/analyze_papers.py` parses question numbers and saves all 460 questions to `data/questions_v2.csv`. The text is raw OCR (occasionally garbled or merged across questions) and its `category` column is only a rough automatic guess — not the topic tag.
3. `tools/topic_weights.py` produces automatic section/topic matrices for a rough first pass.
4. The **per-question data** (compiled with AI assistance) comes from reading every 2024–2026 question and recording its section and topic in `data/question_topics_2024_2026.csv` (300 rows, one per question); `data/topic_tally_2024_2026.csv` and `data/section_weights.csv` are summaries of that file. The automatic classifier mislabels many questions (it leaves many math questions as "Other"), so trust the per-question file and the tally, not the auto output. Because the reading was AI-assisted, treat the tags as a checked first pass and report any mislabel with the year and question number.
5. `python tools/verify_tally.py` checks that the per-question file, the tally, `section_weights.csv` and the tables in `docs/topic-weights.md` all agree. Method and caveats: [`data/README.md`](../data/README.md).

Requirements: Python 3.10+, `pip install -r tools/requirements.txt`.
