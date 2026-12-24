# AI-means-love ❤️

![AI-means-love](assets/banner.svg)

[![Validate](https://github.com/tssc/AI-means-love/actions/workflows/validate.yml/badge.svg)](https://github.com/tssc/AI-means-love/actions/workflows/validate.yml)

**EN** · [ZH-CN](i18n/zh-CN/README.md) · [ZH-TW](i18n/zh-TW/README.md) · [JA](i18n/ja/README.md) · [KO](i18n/ko/README.md) · [ES](i18n/es/README.md) · [FR](i18n/fr/README.md) · [DE](i18n/de/README.md) · [PT](i18n/pt-BR/README.md) · [RU](i18n/ru/README.md)

> **Our foundation: Stay hungry. Stay foolish.** · *Simplicity is the ultimate sophistication.* — Steve Jobs


> **AI means love.**
> In Chinese, "AI" is pronounced exactly like 愛 — the word for *love*. We record every step of artificial intelligence because we believe its progress should be measured by how it helps, heals and connects people.

A living, verifiable **chronicle of AI history**: first backfilled from the 1950 Turing Test to today, then updated with **one carefully checked entry every day**. No hype, no invented stories — just the record of a world progressing, one day at a time.

## 🌳 The AI Family Tree

![The AI Family Tree](assets/family-tree.svg)

One trunk, five families — every model has ancestors. The trunk runs from the 1950 Turing Test to AlphaGo; the red node is the **2017 Transformer**, the big bang almost everything alive today descends from. Five families grow out of it: **GPT · Open · China · Creative · Agents & Science**.

▶ [Watch the 18-second tour](assets/family-tree-tour.mp4) · [Read the family stories →](FAMILY.md)

## 🎨 Logo Evolution

| Mark | Then → Now | The story in one line |
|---|---|---|
| OpenAI | wordmark → knot → redrawn blossom (2025) | A math knot, re-drawn to look more human |
| Google DeepMind | two labs → one spark | Rivals under one roof, merged into a single spark |
| Claude (Anthropic) | the warm starburst | Safety research with a human face |
| Meta AI | the gradient loop | AI as a ring around the chats you already have |
| DeepSeek | the blue whale | Huge, quiet, from the deep — surfacing with open weights |
| Mistral | pixel stripes | Part flag, part game sprite, named for a cold French wind |

[Read the full logo stories →](LOGOS.md)

## 🔐 Side chronicle: The Great Crypto Heists

The main timeline stays AI-only. In a side room we keep the security history behind the AI-for-cybersecurity entries: the 2026 Binance heist ($6.3B, the largest crypto theft ever) and the eight major thefts before it — Bybit, Poly Network, Ronin, Coincheck, Mt. Gox and more.

[Read the heists page →](HEISTS.md)

## What this project does

1. **A verifiable chronicle** — `TIMELINE.md`
   Every entry has a date, what happened, **why it matters — the good it brings**, and sources. Dates are exact to the day when verifiable; otherwise only the month is given. Nothing is made up.
2. **Structured data** — `data/events.json`
   The same history in machine-readable form, ready to power a visual timeline website, charts, videos and daily digests.
3. **One entry a day** — `daily/YYYY-MM-DD.md`
   Each day we select the single event most worth remembering. If nothing qualifies, we honestly write "no entry today" and say why.

## What earns a place in history

✅ Major model or product launches, milestone papers, major open-source releases, scientific breakthroughs (medicine, proteins, accessibility…), and policy or governance events with wide impact
❌ Rumors, pure marketing, one-day stock moves, unsourced claims

Every entry requires an **official source first, plus at least one independent source** for cross-checking. See `docs/DAILY_UPDATE.md` and the multilingual rules in `docs/I18N.md`.

## Use the data

- **Browse it** — the searchable web timeline: **https://tssc.github.io/AI-means-love/** (search, era/year filters, EN/中文 toggle).
- **Query it** — a zero-dependency CLI over the dataset:

  ```bash
  git clone https://github.com/tssc/AI-means-love.git
  cd AI-means-love
  python3 tools/aiml.py stats
  python3 tools/aiml.py search Transformer
  python3 tools/aiml.py list --year 2026 --lang en
  python3 tools/aiml.py export --format csv --out events.csv
  ```

- **Build on it** — `data/events.json` is the canonical dataset; its contract is `data/events.schema.json`. Every push is checked by `scripts/validate.py` (schema, count, five-language parity, date order) and the pytest suite in CI.
- **Reuse it** — the chronicle is an open dataset: charts, videos, digests, and research are welcome. Please keep the source notes (`source_status`) attached so the verification travels with the data.

## Repository structure

```
AI-means-love/
├── README.md / TIMELINE.md     # English (canonical source)
├── index.html                  # Searchable web timeline (GitHub Pages)
├── FAMILY.md / LOGOS.md        # Family tree + logo evolution (EN + ZH-CN)
├── HEISTS.md                   # Side chronicle: the great crypto heists (EN + ZH-CN; not in the timeline)
├── i18n/<locale>/              # README + TIMELINE per language
├── data/events.json            # Structured events (canonical)
├── data/events.schema.json     # Dataset contract (JSON Schema)
├── tools/aiml.py               # CLI: list · search · show · stats · export
├── scripts/validate.py         # Data validation (runs in CI)
├── tests/                      # pytest suite
├── daily/                      # One entry per day
├── assets/                     # Banner and images
└── docs/                       # DAILY_UPDATE.md · I18N.md
```

## Translation status

**Full (README + 117-entry TIMELINE):** EN · ZH-CN · ZH-TW · JA · KO
**README full, TIMELINE in progress:** ES · FR · DE · PT · RU

English is the canonical source; other languages sync from it under the rules in `docs/I18N.md`. Translation PRs are very welcome.

## The name

- **AI** sounds like **愛 (love)**: technology for good is not a slogan here — it is the last column of every entry: *how does this make people's lives better?*
- That is what sets this chronicle apart from a plain timeline: it records not only what happened, but what it means for ordinary people.

## Contributing

Spotted a wrong date, a missing milestone, or a better source? Open an Issue or PR with the date, a source link and one sentence of explanation. The full verification rules and data format are in [CONTRIBUTING.md](CONTRIBUTING.md); project changes are tracked in [CHANGELOG.md](CHANGELOG.md).

## Projects we love

Six projects that share this chronicle's spirit — open, generous, and useful to ordinary people. Stars as of Oct 2026.

- **[codecrafters-io/build-your-own-x](https://github.com/codecrafters-io/build-your-own-x)** ★556k — Learn by rebuilding the tech you love, from scratch — the *stay hungry* way to truly understand.
- **[freeCodeCamp/freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp)** ★457k — Free coding education for the whole world; it has already helped 100,000+ people land their first developer job.
- **[EbookFoundation/free-programming-books](https://github.com/EbookFoundation/free-programming-books)** ★400k — Freely available programming books in 40+ languages — knowledge, shared, with no paywall.
- **[ollama/ollama](https://github.com/ollama/ollama)** ★184k — Run open models (DeepSeek, Qwen, Gemma…) on your own machine: AI that belongs to everyone, with privacy at home.
- **[huggingface/transformers](https://github.com/huggingface/transformers)** ★168k — The open hub of modern AI: 1M+ model checkpoints, shared so the frontier is never locked away.
- **[openai/whisper](https://github.com/openai/whisper)** ★111k — Open-source speech recognition: subtitles, transcripts and accessibility — letting everyone “read” sound.

*Rotated occasionally — know a project that belongs here? Suggest it in an Issue.*

## License

Content and data (timelines, entries, dataset, docs, images) are licensed under [CC BY 4.0](LICENSE-CONTENT.md) — free to use with attribution. Code (tools, scripts, tests, website) is licensed under [MIT](LICENSE).

## Status

- [x] Backfill v1: 1950–2026, 79 entries (2026-10-26)
- [x] Published on GitHub (2026-10-26, https://github.com/tssc/AI-means-love)
- [x] Multilingual: 10 languages, English canonical (2026-10-26)
- [x] Homepage recommends six kindred open-source projects — see "Projects we love" below (2026-10-26)
- [x] Daily updates running (every day at 21:00 CST an entry is verified against two sources and submitted)
- [x] Visual pages: the AI family tree (image + 21s video tour) and logo evolution (2026-10-28)
- [x] v1.0.0: open dataset + CLI + CI validation + searchable web timeline (2026-12-18)

---
*Maintained daily. Because the world is progressing.*
