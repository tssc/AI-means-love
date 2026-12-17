#!/usr/bin/env python3
"""aiml — command-line query tool for the AI-means-love chronicle.

Reads data/events.json (111 dated entries in AI history) and lets you list,
search, inspect, summarise and export them from the terminal.

Pure standard library. Run `python3 tools/aiml.py --help` for usage.
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from collections import Counter
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data" / "events.json"
CSV_FIELDS = ["date", "title", "era", "summary", "title_en", "summary_en"]


def load_events(data_path: Path) -> dict:
    try:
        with data_path.open(encoding="utf-8") as fh:
            return json.load(fh)
    except FileNotFoundError:
        print(f"error: data file not found: {data_path}", file=sys.stderr)
        raise SystemExit(2)
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON in {data_path}: {exc}", file=sys.stderr)
        raise SystemExit(2)


def title_of(event: dict, lang: str) -> str:
    return event["title_en"] if lang == "en" else event["title"]


def summary_of(event: dict, lang: str) -> str:
    return event["summary_en"] if lang == "en" else event["summary"]


def cmd_list(args: argparse.Namespace, events: list[dict]) -> int:
    shown = 0
    for event in events:
        if args.year and not event["date"].startswith(str(args.year)):
            continue
        if args.era and event["era"] != args.era:
            continue
        print(f"{event['date']}  {title_of(event, args.lang)}")
        shown += 1
    if shown == 0:
        print("（无匹配条目 / no matching entries）", file=sys.stderr)
    return 0


def excerpt(text: str, keyword: str, width: int = 45) -> str:
    idx = text.lower().find(keyword.lower())
    if idx < 0:
        return text[: width * 2] + ("…" if len(text) > width * 2 else "")
    start = max(0, idx - width)
    end = min(len(text), idx + len(keyword) + width)
    snippet = text[start:end].replace("\n", " ")
    return ("…" if start > 0 else "") + snippet + ("…" if end < len(text) else "")


def cmd_search(args: argparse.Namespace, events: list[dict]) -> int:
    keyword = args.keyword.lower()
    hits = 0
    for event in events:
        fields = [event["title"], event["title_en"], event["summary"], event["summary_en"]]
        if not any(keyword in field.lower() for field in fields):
            continue
        hits += 1
        print(f"{event['date']}  {title_of(event, args.lang)}")
        # Prefer an excerpt from the requested language's summary; fall back
        # to whichever field actually contains the keyword.
        summary = summary_of(event, args.lang)
        if keyword not in summary.lower():
            for field in fields:
                if keyword in field.lower():
                    summary = field
                    break
        print(f"    {excerpt(summary, args.keyword)}")
    if hits == 0:
        print(f"（未找到「{args.keyword}」/ no matches for {args.keyword!r}）", file=sys.stderr)
    else:
        print(f"\n共 {hits} 条命中 / {hits} match(es)", file=sys.stderr)
    return 0


def print_event(index: int, event: dict, lang: str) -> None:
    print(f"第 {index} 条 / Entry {index}")
    print(f"日期 Date: {event['date']}")
    print(f"时代 Era: {event['era']}")
    print(f"标题 Title: {title_of(event, lang)}")
    other = "en" if lang == "zh" else "zh"
    print(f"标题（{other}）: {title_of(event, other)}")
    print(f"\n摘要 Summary:\n{summary_of(event, lang)}")
    print(f"\n来源状态 Source status: {event.get('source_status', '')}")


def cmd_show(args: argparse.Namespace, events: list[dict]) -> int:
    target = args.target
    if target.isdigit():
        index = int(target)
        if not 1 <= index <= len(events):
            print(f"error: 序号超出范围 / index out of range: {index} (1–{len(events)})",
                  file=sys.stderr)
            return 1
        print_event(index, events[index - 1], args.lang)
        return 0
    matches = [(i + 1, e) for i, e in enumerate(events) if e["date"] == target]
    if not matches:
        print(f"error: 未找到日期为 {target} 的条目 / no entry dated {target}", file=sys.stderr)
        return 1
    for pos, (index, event) in enumerate(matches):
        if pos:
            print("\n---\n")
        print_event(index, event, args.lang)
    return 0


def cmd_stats(args: argparse.Namespace, data: dict) -> int:
    events = data["events"]
    dates = sorted(e["date"] for e in events)
    print(f"总条数 Total entries: {len(events)} (count 字段: {data.get('count')})")
    print(f"数据更新 Updated: {data.get('updated', '')}")
    print(f"日期范围 Date range: {dates[0]} ～ {dates[-1]}")
    print("\n各时代条数 Entries by era:")
    era_counts: Counter = Counter()
    era_order: list[str] = []
    for event in events:
        if event["era"] not in era_counts:
            era_order.append(event["era"])
        era_counts[event["era"]] += 1
    for era in era_order:
        print(f"  {era}: {era_counts[era]}")
    print("\n各年份条数 Entries by year:")
    year_counts = Counter(e["date"][:4] for e in events)
    for year in sorted(year_counts):
        print(f"  {year}: {year_counts[year]}")
    return 0


def export_csv(events: list[dict]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=CSV_FIELDS)
    writer.writeheader()
    for event in events:
        writer.writerow({field: event.get(field, "") for field in CSV_FIELDS})
    return buf.getvalue()


def export_md(events: list[dict]) -> str:
    def cell(text: str) -> str:
        return str(text).replace("|", "\\|").replace("\n", " ")

    lines = [
        "| " + " | ".join(CSV_FIELDS) + " |",
        "| " + " | ".join("---" for _ in CSV_FIELDS) + " |",
    ]
    for event in events:
        lines.append("| " + " | ".join(cell(event.get(f, "")) for f in CSV_FIELDS) + " |")
    return "\n".join(lines) + "\n"


def cmd_export(args: argparse.Namespace, events: list[dict]) -> int:
    content = export_csv(events) if args.format == "csv" else export_md(events)
    if args.out:
        Path(args.out).write_text(content, encoding="utf-8")
        print(f"已导出 {len(events)} 条到 {args.out} / exported {len(events)} entries to {args.out}",
              file=sys.stderr)
    else:
        sys.stdout.write(content)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aiml",
        description="AI-means-love 编年史查询工具 / query tool for the AI-means-love chronicle",
    )
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA,
                        help="events.json 路径（默认仓库 data/events.json）")
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="按日期列出条目 / list entries by date")
    p_list.add_argument("--year", type=int, help="只看某一年 / filter by year")
    p_list.add_argument("--era", help="只看某个时代 / filter by era (中文时代名)")
    p_list.add_argument("--lang", choices=["zh", "en"], default="zh", help="标题语言")

    p_search = sub.add_parser("search", help="关键词搜索 / keyword search")
    p_search.add_argument("keyword", help="关键词 / keyword")
    p_search.add_argument("--lang", choices=["zh", "en"], default="zh", help="输出语言")

    p_show = sub.add_parser("show", help="显示单条完整信息 / show one entry in full")
    p_show.add_argument("target", help="序号（从 1 起）或日期 YYYY-MM-DD / index or date")
    p_show.add_argument("--lang", choices=["zh", "en"], default="zh", help="输出语言")

    sub.add_parser("stats", help="总数、日期范围、时代与年份分布 / statistics")

    p_export = sub.add_parser("export", help="导出全部条目 / export all entries")
    p_export.add_argument("--format", choices=["csv", "md"], required=True)
    p_export.add_argument("--out", help="输出文件（默认打印到终端）/ output file")
    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = build_parser().parse_args(argv)
    data = load_events(args.data)
    events = data["events"]
    if args.command == "list":
        return cmd_list(args, events)
    if args.command == "search":
        return cmd_search(args, events)
    if args.command == "show":
        return cmd_show(args, events)
    if args.command == "stats":
        return cmd_stats(args, data)
    if args.command == "export":
        return cmd_export(args, events)
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        # Downstream closed the pipe (e.g. `| head`); exit quietly.
        import os

        devnull = os.open(os.devnull, os.O_WRONLY)
        os.dup2(devnull, sys.stdout.fileno())
        raise SystemExit(0)
