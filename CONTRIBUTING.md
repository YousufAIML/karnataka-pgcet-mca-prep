# Contributing

Thanks for helping. This is a study resource for Karnataka PGCET MCA candidates, built from real papers.

## Most useful contributions

1. **A new year's paper** — when KEA publishes a new MCA paper and answer key, open an issue first so we can check the version code and key format.
2. **Fixing a topic tag** — if a question in `data/topic_tally_2024_2026.csv` is in the wrong topic, open an issue with the year and question number. The hand tally is the source of truth behind the docs.
3. **Improving the parser** — some scanned pages OCR badly; see `tools/analyze_papers.py`.
4. **Docs** — clearer wording, a new free resource, or a fix to a broken link.

## How to contribute

1. Fork the repo and create a branch.
2. Keep data in CSV, one row per item, UTF-8.
3. If you change a tally, update `docs/topic-weights.md` tables in the same pull request.
4. Run the scripts in `tools/` if you touch them and mention the result in the PR.
5. Open a pull request describing what changed and why.

## Please don't

- Commit personal data (your own scores, names, email addresses).
- Commit `ocr/` (generated) or `__pycache__/`.
- Add coaching-institute material you don't have rights to.
- Change a count without saying which question numbers it is based on.

## Style

- Python 3.10+, standard library where possible.
- Markdown: short paragraphs, tables where they help, no marketing language.
- Dates are optional — this project deliberately avoids fixed-week schedules.
