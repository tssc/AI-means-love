# aiml — AI-means-love 查询工具

`tools/aiml.py` 是一个纯标准库的命令行工具，用来查询本仓库的编年史数据 `data/events.json`（111 条带日期的 AI 史节点，中英双语）。它默认读取仓库根目录下的 `data/events.json`，也可用 `--data <路径>` 指定其他数据文件。`--lang zh|en` 切换输出语言（默认中文）。

```bash
python3 tools/aiml.py stats                      # 总数、日期范围、时代与年份分布
python3 tools/aiml.py list --year 2026           # 列出 2026 年的条目
python3 tools/aiml.py search Cursor              # 搜索关键词（中英标题与摘要）
python3 tools/aiml.py show 2026-11-13            # 按日期看单条详情（也可用序号，如 show 77）
python3 tools/aiml.py export --format csv --out events.csv   # 导出 CSV（或 --format md）
```

子命令：`list`（`--year`、`--era` 过滤）、`search`（不区分大小写，输出命中摘要节选）、`show`（序号从 1 起，或日期）、`stats`、`export`（`csv` / `md`）。运行 `python3 tools/aiml.py --help` 查看完整用法。测试在 `tests/test_aiml.py`：`python3 -m pytest tests/ -q`。

---

# aiml — AI-means-love query tool

`tools/aiml.py` is a pure-standard-library command-line tool for querying this repository's chronicle data, `data/events.json` (111 dated milestones in AI history, in Chinese and English). It reads `data/events.json` at the repository root by default; pass `--data <path>` to point it elsewhere. Use `--lang zh|en` to switch the output language (Chinese by default).

```bash
python3 tools/aiml.py stats                      # totals, date range, era/year breakdown
python3 tools/aiml.py list --era 个人智能体时代     # list one era's entries
python3 tools/aiml.py search "AlphaFold" --lang en
python3 tools/aiml.py show 1                     # first entry (1950, the Turing Test)
```

Subcommands: `list` (`--year`, `--era` filters), `search` (case-insensitive, with excerpts), `show` (1-based index or a date), `stats`, and `export` (`csv` / `md`). Run `python3 tools/aiml.py --help` for full usage. Tests live in `tests/test_aiml.py`: `python3 -m pytest tests/ -q`.
