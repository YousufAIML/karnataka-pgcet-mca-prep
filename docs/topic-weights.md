# Topic weights — counted from the real papers

## Method

Every question in the **2024, 2025 and 2026** papers — 300 questions — was read and tagged by topic (compiled with AI assistance and checked against the printed papers). These are **not official KEA statistics**: KEA publishes no topic weights. The 2022–2023 papers use the old 80-question pattern and are excluded from these weights.

- Per-question tags (source of truth): [`data/question_topics_2024_2026.csv`](../data/question_topics_2024_2026.csv)
- Summary counts: [`data/topic_tally_2024_2026.csv`](../data/topic_tally_2024_2026.csv)
- All 460 parsed questions (raw OCR text): [`data/questions_v2.csv`](../data/questions_v2.csv)
- Run `python tools/verify_tally.py` to confirm every table below reconciles with the per-question file.

Sections follow the printed blocks in each paper. A few questions are off-topic for the block they sit in (see [known edge cases](../data/README.md#known-edge-cases-and-judgment-calls)); they stay in the block where they were printed. Shares are rounded, so columns may add to 99–101%.

---

## Section weights

| Section | 2024 | 2025 | 2026 | Total (300 Q) | Avg / paper | Share |
|---|---:|---:|---:|---:|---:|---:|
| Mathematics | 25 | 25 | 30 | 80 | **26.7** | 27% |
| Computer Awareness | 20 | 23 | 25 | 68 | **22.7** | 23% |
| Analytical Ability (Reasoning + Quant) | 19 | 18 | 15 | 52 | **17.3** | 17% |
| General Awareness | 20 | 19 | 20 | 59 | **19.7** | 20% |
| General English | 16 | 15 | 10 | 41 | **13.7** | 14% |
| **Total** | 100 | 100 | 100 | 300 | 100 | 100% |

**Math + Computer + Aptitude ≈ 67 marks. GA + English ≈ 33 marks.**

---

## Mathematics — 80 questions

| Topic | 2024 | 2025 | 2026 | Total | Share | What they ask |
|---|---:|---:|---:|---:|---:|---|
| Coordinate Geometry | 4 | 6 | 7 | **17** | 21% | Distance between foci, midpoint, line equations, intersection, circle, parabola, ellipse, hyperbola, eccentricity, latus rectum, tangent, reflection, 3-D lines, scaling |
| Probability & Counting | 4 | 3 | 7 | **14** | 18% | Addition/multiplication rules, mutually exclusive events, conditional probability, dice, cards, arrangements, committee selection |
| Trigonometry | 5 | 4 | 4 | **13** | 16% | Standard values, identities, general solutions, inverse functions, principal values, triangle properties |
| Algebra & Progressions | 4 | 4 | 4 | **12** | 15% | Expansion, factorization, quadratic equations & roots, simultaneous equations, logs, AP/GP, binomial theorem, series |
| Boolean algebra | 5 | 3 | 3 | **11** | 14% | Boolean laws, duality, De Morgan, simplification, logic gates |
| Matrices & Sets | 1 | 2 | 3 | **6** | 8% | Matrix algebra (A+B, AB, AA′), determinant, sets, universal set |
| Statistics | 1 | 3 | 1 | **5** | 6% | Standard deviation, variance, correlation coefficient, regression lines, skewness |
| Number systems (binary) | 0 | 0 | 1 | 1 | 1% | Binary arithmetic asked in the math block |
| Commercial arithmetic | 1 | 0 | 0 | 1 | 1% | Stock / income |

**Priority:** Coordinate → Probability/Counting → Trigonometry → Algebra → Boolean → Matrices/Sets → Statistics.

**What is almost never asked:** calculus (differentiation/integration had 0 questions in 2024–2026), vectors, advanced 3-D geometry. Do not study them.

---

## Computer Awareness — 68 questions

| Topic | 2024 | 2025 | 2026 | Total | Share | What they ask |
|---|---:|---:|---:|---:|---:|---|
| Data Representation & Binary | 9 | 9 | 8 | **26** | 38% | Binary/octal/hex conversion, 1's and 2's complement, BCD, ASCII/Unicode, floating point, binary arithmetic, storage units |
| Computer Fundamentals | 5 | 4 | 9 | **18** | 26% | CPU, registers (IR/MAR/MDR), memory hierarchy, cache, input/output devices, software types, language generations, compiler/assembler, instruction cycle, operator precedence, memory chip organization |
| Operating Systems | 4 | 4 | 4 | **12** | 18% | OS functions, system calls, booting, scheduling (FCFS/SJF/RR/priority), process states, RTOS, Linux kernel, Windows safe mode, multitasking |
| DBMS | 1 | 1 | 3 | **5** | 7% | Information/database systems, data models, database users, DDL/DML |
| Internet Web & Networks | 1 | 1 | 1 | **3** | 4% | HTML/UTF-8 encoding, internet basics (IP address, protocols), WAMP |
| Security | 0 | 2 | 0 | **2** | 3% | Computer viruses, passwords |
| Boolean/Gates | 0 | 1 | 0 | 1 | 1% | Universal gates (NAND, NOR) |
| Probability (inside this block) | 0 | 1 | 0 | 1 | 1% | Simple distribution question (2025 Q43) |

**One in every three computer questions is number systems.** Master it first — it is mechanical, practice-heavy and the easiest full-marks block in the exam.

---

## Analytical Ability — 52 questions

Split **52% reasoning (27 Q) / 48% arithmetic (25 Q)** — almost 50/50.

### Reasoning (27 Q)

| Type | Count | Notes |
|---|---:|---|
| Number/letter series | 4 | 3 in 2025, 1 in 2026 |
| Syllogism / statement–conclusion | 4 | every year |
| Calendar / clock | 3 | every year |
| Coding–decoding | 2 | 2025, 2026 |
| Blood relations | 2 | 2024, 2025 |
| Dice | 2 | 2024, 2025 |
| Data sufficiency (format) | 2 | 2025 Q49–50 (blood-relation and coding items in DS format) |
| Ranking | 1 | 2024 |
| Alphabet/letter manipulation | 1 | 2024 |
| Venn diagram | 1 | 2026 |
| Odd one out | 1 | 2026 |
| Figure rotation | 1 | 2026 |
| Cause–effect | 1 | 2025 |
| Logical deduction | 1 | 2024 |
| Symbol/age reasoning | 1 | 2026 |
| Observation counting | 1 | 2024 |
| Process/step ordering | 1 | 2026 |

**Reasoning priority:** series, syllogism, calendar/clock, coding, blood relations, dice.

### Arithmetic (25 Q)

| Type | Count | Notes |
|---|---:|---|
| Ratio / mixture / partnership | 3 | 2024 ×2, 2025 |
| Speed / train / boat | 3 | 2024 ×2, 2025 |
| Number problems / divisibility | 3 | all 2026 |
| Data interpretation (pie/table) | 3 | 2025 ×2, 2026 |
| Geometry / height / mensuration | 3 | 2024 ×2, 2025 |
| Profit & loss | 2 | 2024, 2025 |
| Time & work | 2 | 2024, 2025 |
| Ages | 2 | 2024, 2025 |
| Simple / compound interest | 1 | 2025 |
| Averages | 1 | 2026 |
| Time calculation | 1 | 2024 |
| Equations / surds | 1 | 2026 |

**Arithmetic priority:** ratio/mixture, speed/train, number problems, DI, profit/loss, time–work.

---

## General Awareness — 59 questions

This is **not** a current-affairs section. It is a business-awareness section with a health/culture tail.

| Area | 2024 | 2025 | 2026 | Total | Share | Examples from the papers |
|---|---:|---:|---:|---:|---:|---|
| Business Finance Industry & Management | 14 | 11 | 11 | **36** | 61% | Central bank/RBI functions, SEBI, IPO, primary market, P/E ratio, market capitalization, bonds, GST, Porter's five forces, Gantt chart, Tuckman model, bootstrap, startups, venture capital, cabotage, intermodal transport, e-commerce C2C, business letters, entrepreneurship |
| Health | 2 | 5 | 2 | **9** | 15% | Vitamins and deficiency diseases, Health Belief Model, PMSBY, IMR/MMR, healthcare disparities, cultural humility |
| Science & Technology | 1 | 1 | 3 | **5** | 8% | General relativity, LiDAR/ADAS, Nobel Prize, sublimation, Earth's mantle |
| Culture & History | 2 | 1 | 2 | **5** | 8% | Cultural lag, cultural assimilation, inclusive workplace, Indian history events, gender studies |
| Polity & Governance | 1 | 1 | 2 | **4** | 7% | Governance principles, government projects (Nanna Bhoomi, e-Kshana, Kaveri, Shakti), MSME schemes, NCTE |

**GA priority:** business/finance first; health second; then culture/governance/science. Do not read the whole newspaper — the business pages are enough.

---

## General English — 41 questions

| Area | 2024 | 2025 | 2026 | Total | Share | What they ask |
|---|---:|---:|---:|---:|---:|---|
| Grammar & Usage | 6 | 5 | 2 | **13** | 32% | Error detection, sentence improvement, word forms & fill-in-the-blank, active/passive, clauses, non-finites, jumbled sentence parts, grammatical correctness |
| Comprehension & ordering | 6 | 5 | 4 | **15** | 37% | One full passage each year (5 Q in 2024, 4 in 2025, 3 in 2026) + sentence ordering (1 Q each year) |
| Vocabulary | 4 | 5 | 4 | **13** | 32% | Synonyms, antonyms, idioms/phrases, one-word substitution, spelling, word choice in context |
| **Total** | 16 | 15 | 10 | **41** | 100% | |

All three blocks are almost equal (13–15 Q each). **Do not skip comprehension** because it "looks long" — it is the biggest third of the section.

---

## The ranked list — average marks per paper

| Rank | Topic | Marks/paper | Section |
|---:|---|---:|---|
| 1 | **Business, finance, industry & management** | **12.0** | GA |
| 2 | Reasoning (all types) | 9.0 | Aptitude |
| 3 | **Number systems, binary & data representation** | **8.7** | Computer |
| 4 | Arithmetic (all types) | 8.3 | Aptitude |
| 5 | Computer fundamentals | 6.0 | Computer |
| 6 | Coordinate geometry | 5.7 | Math |
| 7 | English comprehension & ordering | 5.0 | English |
| 8 | Probability & counting | 4.7 | Math |
| 9 | Trigonometry | 4.3 | Math |
| 10 | English grammar | 4.3 | English |
| 11 | English vocabulary | 4.3 | English |
| 12 | Algebra & progressions | 4.0 | Math |
| 13 | Operating systems | 4.0 | Computer |
| 14 | Boolean algebra | 3.7 | Math |
| 15 | Health & nutrition | 3.0 | GA |
| 16 | Matrices & sets | 2.0 | Math |
| 17 | Statistics | 1.7 | Math |
| 18 | DBMS | 1.7 | Computer |
| 19 | Culture & history | 1.7 | GA |
| 20 | Science & technology | 1.7 | GA |

### Three things this table shows that most advice misses

1. **Business/finance GA is the single largest topic in the exam** — bigger than any math topic. Twenty minutes a day on the business page beats an extra hour of calculus.
2. **Reasoning + Arithmetic = 17.3 marks** — more than all of General English (13.7) and nearly as much as the whole Computer Awareness section (22.7). It is also faster to improve than mathematics.
3. **Data representation alone is 8.7 marks** — the easiest full-marks block in the paper.

## Caveats

- Tags were compiled with AI assistance from the printed questions; they are study-planning judgments, not KEA data. If a tag looks wrong, open an issue with the year and question number.
- Counts are by topic as it appears in the question, not by official syllabus heading.
- Section counts can shift by 1–2 questions because some questions sit in another section's block (2024 Q1, 2025 Q43, 2026 Q17).
- 2027 could shift a few questions between sections. The ranges (Math 25–30, Computer 20–25, Aptitude 15–19, GA 19–20, English 10–16) are what to plan for.
