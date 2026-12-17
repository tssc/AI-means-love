# Changelog

All notable changes to AI-means-love are recorded here. The chronicle
itself grows daily; this file tracks the project around it.

## [1.0.0] — 2026-12-18

The project becomes a proper open-source package.

- Dual licensing: content and data under CC BY 4.0, code under MIT (see `LICENSE` and `LICENSE-CONTENT.md`).
- Data contract: `data/events.schema.json` plus `scripts/validate.py`
  checking schema conformance, count consistency, five-language row
  parity, and date order.
- Continuous integration: GitHub Actions runs validation and tests on
  every push and pull request.
- Command-line tool `tools/aiml.py`: list, search, show, stats, and
  CSV/Markdown export over the dataset, with a pytest suite.
- Searchable web timeline (`index.html`, GitHub Pages): era and year
  filters, bilingual (EN/中文) interface, per-entry source notes.
- `CONTRIBUTING.md` with the project's verification rules.
- Timeline at 111 entries after the December backfill round.

## [0.3.0] — 2026-10-31

- Side chronicle `HEISTS.md` (EN + 简中): major crypto-theft cases as
  background to the AI-security entries, kept out of the main timeline.

## [0.2.0] — 2026-10-29

- Visual upgrade: AI family tree (`FAMILY.md`, SVG/PNG, 21-second tour
  video) and logo evolution stories (`LOGOS.md`), embedded directly in
  the EN and 简中 homepages.

## [0.1.0] — 2026-10-26

- Launch: README, TIMELINE backfill v1 (1950–2026), `data/events.json`,
  daily-update and i18n guides.
- Ten languages: EN full; zh-CN/zh-TW/ja/ko README + timeline; es/fr/de/
  pt/ru README with timeline framework.
- "Projects we love" recommendations on the homepage.
