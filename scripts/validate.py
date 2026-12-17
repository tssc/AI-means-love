#!/usr/bin/env python3
"""Validate the AI-means-love dataset and its five timeline editions.

Run from the repository root:

    python3 scripts/validate.py

Checks (stdlib only, no third-party packages):

  (a)  data/events.json parses and satisfies the key constraints of
       data/events.schema.json (hand-checked here, no jsonschema import).
  (b)  count == len(events).
  (c)  Every timeline edition has exactly len(events) data rows.
  (c2) The date columns of the five editions agree position by position
       (localized date labels are whitelisted, see below).
  (d)  Event dates are non-decreasing (two documented exceptions are
       whitelisted by title, see below).
  (e)  Each event's date matches the EN timeline's date cell at the same
       position (three non-ISO EN labels are whitelisted by title).

Exits 0 when everything passes, 1 otherwise, printing every problem found.
"""

import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVENTS_JSON = ROOT / "data" / "events.json"
TIMELINES = {
    "EN": ROOT / "TIMELINE.md",
    "ZH-CN": ROOT / "i18n" / "zh-CN" / "TIMELINE.md",
    "ZH-TW": ROOT / "i18n" / "zh-TW" / "TIMELINE.md",
    "JA": ROOT / "i18n" / "ja" / "TIMELINE.md",
    "KO": ROOT / "i18n" / "ko" / "TIMELINE.md",
}

DATE_RE = re.compile(r"^(\d{4})(?:-(0[1-9]|1[0-2])(?:-(0[1-9]|[12]\d|3[01]))?)?$")
FULL_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
LANG_RE = re.compile(r"^[a-z]{2,3}(-[A-Za-z]{2,4})?$")
YEAR_RE = re.compile(r"\d{4}")

TOP_LEVEL_KEYS = {"project", "updated", "count", "events", "languages", "canonical_language"}
EVENT_KEYS = {"date", "title", "era", "summary", "source_status", "title_en", "summary_en"}
HEADER_WORDS = {"Date", "日期", "日付", "날짜"}

# (d) Ordering exceptions, keyed by event title. Both are coarse-precision
# dates that string comparison reads as "earlier" than a finer date in the
# same period; semantically both sit inside their period, so they are not
# ordering mistakes. Any *new* inversion must be added here consciously.
ORDER_WHITELIST = {
    # Whole-year summary for 2025 (date "2025"), placed after the year's
    # dated entries (2025-01-20 DeepSeek-R1). "2025" < "2025-01-20" as a
    # string, but the entry covers the whole year.
    "智能体元年": "whole-year summary (date '2025') placed after 2025-01-20",
    # Month-precision entry (date "2026-09"; the sources give no exact
    # day), placed after 2026-09-08 within the same month.
    # "2026-09" < "2026-09-08" as a string.
    "最高法发布涉 AI 纠纷审理意见": "month-precision entry (date '2026-09') placed after 2026-09-08",
}

# (e) Events whose EN timeline date cell is a non-ISO label instead of the
# events.json date. Keyed by event title -> expected EN date-cell text.
EN_LABEL_WHITELIST = {
    # events date "1956-08"; the EN timeline uses the season label.
    "达特茅斯会议": "Summer 1956",
    # events date "1980"; the EN timeline marks the year as circa.
    "专家系统商用": "c. 1980",
    # events date "1987" (start year); the EN timeline shows the full span.
    "第二次 AI 寒冬开始": "1987–1993",
}

# (c2) EN date labels that are legitimately localized in other editions
# (e.g. "Summer 1956" -> "1956 夏" / "1956 여름"). At such a position the
# five cells may differ, but every cell must still carry the same year.
LOCALIZED_DATE_LABELS = {
    "Summer 1956": "season label, localized per edition",
    "c. 1980": "circa label, localized per edition",
    "2025": "whole-year label, localized per edition (2025 全年 / 2025 年 / 2025년)",
}

errors = []


def fail(check, message):
    errors.append(f"[{check}] {message}")


def is_valid_calendar_date(y, m, d):
    try:
        date(int(y), int(m), int(d))
        return True
    except ValueError:
        return False


def check_event_date(check, where, value):
    """Validate one events.json date string (schema pattern + calendar)."""
    m = DATE_RE.match(value)
    if not m:
        fail(check, f"{where}: date {value!r} does not match YYYY[-MM[-DD]]")
        return
    y, mo, d = m.groups()
    if mo and d and not is_valid_calendar_date(y, mo, d):
        fail(check, f"{where}: date {value!r} is not a real calendar date")


def check_structure(data):
    """(a) Hand-checked equivalent of data/events.schema.json."""
    if not isinstance(data, dict):
        fail("a", "events.json: top level is not a JSON object")
        return None

    keys = set(data.keys())
    if keys != TOP_LEVEL_KEYS:
        fail("a", f"events.json: top-level keys {sorted(keys)} != expected {sorted(TOP_LEVEL_KEYS)}")

    project = data.get("project")
    if not (isinstance(project, str) and project.strip()):
        fail("a", "events.json: 'project' must be a non-empty string")

    updated = data.get("updated")
    if not (isinstance(updated, str) and FULL_DATE_RE.match(updated)):
        fail("a", f"events.json: 'updated' {updated!r} is not YYYY-MM-DD")
    elif not is_valid_calendar_date(*updated.split("-")):
        fail("a", f"events.json: 'updated' {updated!r} is not a real calendar date")

    count = data.get("count")
    if not isinstance(count, int) or isinstance(count, bool) or count < 0:
        fail("a", f"events.json: 'count' {count!r} is not a non-negative integer")

    languages = data.get("languages")
    if not isinstance(languages, list) or not languages:
        fail("a", "events.json: 'languages' must be a non-empty array")
        languages = []
    else:
        for lang in languages:
            if not (isinstance(lang, str) and LANG_RE.match(lang)):
                fail("a", f"events.json: language code {lang!r} is malformed")
        if len(set(languages)) != len(languages):
            fail("a", "events.json: 'languages' contains duplicates")

    canonical = data.get("canonical_language")
    if not (isinstance(canonical, str) and LANG_RE.match(canonical)):
        fail("a", f"events.json: 'canonical_language' {canonical!r} is malformed")
    elif languages and canonical not in languages:
        fail("a", f"events.json: canonical_language {canonical!r} is not listed in 'languages'")

    events = data.get("events")
    if not isinstance(events, list) or not events:
        fail("a", "events.json: 'events' must be a non-empty array")
        return None

    for i, ev in enumerate(events):
        where = f"events[{i}]"
        if not isinstance(ev, dict):
            fail("a", f"{where}: not a JSON object")
            continue
        if set(ev.keys()) != EVENT_KEYS:
            fail("a", f"{where}: keys {sorted(ev.keys())} != expected {sorted(EVENT_KEYS)}")
        for field in EVENT_KEYS:
            value = ev.get(field)
            if not (isinstance(value, str) and value.strip()):
                fail("a", f"{where}: field {field!r} must be a non-empty string")
        if isinstance(ev.get("date"), str):
            check_event_date("a", where, ev["date"])

    return events


def parse_timeline(path):
    """Return [(date_cell, line_number), ...] for a timeline's data rows."""
    if not path.exists():
        fail("c", f"timeline file missing: {path.relative_to(ROOT)}")
        return []
    rows = []
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("| "):
            continue
        cells = line.split("|")
        if len(cells) < 3:
            continue
        date_cell = cells[1].strip()
        if date_cell in HEADER_WORDS:
            continue  # table header row
        if set(date_cell) <= {"-", " "}:
            continue  # table separator row
        if len(cells) != 6:
            fail(
                "c",
                f"{path.relative_to(ROOT)}:{lineno}: data row has {len(cells) - 2} "
                f"columns, expected 4 (date | event | what happened | why it matters)",
            )
            continue
        rows.append((date_cell, lineno))
    return rows


def main():
    print("AI-means-love data validation")
    print("============================")

    # --- load events.json -------------------------------------------------
    try:
        data = json.loads(EVENTS_JSON.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail("a", f"missing file: {EVENTS_JSON.relative_to(ROOT)}")
        data = None
    except json.JSONDecodeError as exc:
        fail("a", f"events.json is not valid JSON: {exc}")
        data = None

    events = check_structure(data) if data is not None else None
    n_events = len(events) if events else 0
    print(f"(a) events.json structure & schema constraints ... "
          f"{'OK' if not errors else 'FAILED'} ({n_events} events)")

    # --- (b) count == len(events) -----------------------------------------
    before = len(errors)
    if events is not None and isinstance(data.get("count"), int):
        if data["count"] != n_events:
            fail("b", f"count is {data['count']} but events has {n_events} entries")
    print(f"(b) count == len(events) ... "
          f"{'OK' if len(errors) == before else 'FAILED'} (count={data.get('count') if data else '?'})")

    # --- parse timelines ----------------------------------------------------
    columns = {lang: parse_timeline(path) for lang, path in TIMELINES.items()}

    # --- (c) row counts ------------------------------------------------------
    before = len(errors)
    for lang, rows in columns.items():
        if events is not None and len(rows) != n_events:
            fail("c", f"{lang} timeline has {len(rows)} data rows, expected {n_events}")
    counts = ", ".join(f"{lang}={len(rows)}" for lang, rows in columns.items())
    print(f"(c) timeline row counts == len(events) ... "
          f"{'OK' if len(errors) == before else 'FAILED'} ({counts})")

    counts_ok = events is not None and all(len(rows) == n_events for rows in columns.values())

    # --- (c2) date columns agree across languages -----------------------------
    before = len(errors)
    if counts_ok:
        en_dates = [d for d, _ in columns["EN"]]
        for label in LOCALIZED_DATE_LABELS:
            if label not in en_dates:
                fail("c2", f"whitelisted localized label {label!r} no longer appears in the EN "
                           "timeline; remove it from LOCALIZED_DATE_LABELS")
        for i in range(n_events):
            cells = {lang: columns[lang][i][0] for lang in TIMELINES}
            if len(set(cells.values())) == 1:
                continue
            en_cell = cells["EN"]
            if en_cell not in LOCALIZED_DATE_LABELS:
                fail("c2", f"row {i + 1}: date cells disagree across languages: {cells}")
                continue
            year = YEAR_RE.search(en_cell).group(0)
            for lang, cell in cells.items():
                if year not in cell:
                    fail("c2", f"row {i + 1}: {lang} date cell {cell!r} does not carry year "
                               f"{year} of the EN label {en_cell!r}")
    print(f"(c2) date columns agree across languages ... "
          f"{'OK' if len(errors) == before else 'FAILED'} "
          f"({len(LOCALIZED_DATE_LABELS)} localized-label rows whitelisted)")

    # --- (d) non-decreasing event dates ---------------------------------------
    before = len(errors)
    if events is not None:
        titles = [ev.get("title") for ev in events if isinstance(ev, dict)]
        for title in ORDER_WHITELIST:
            if title not in titles:
                fail("d", f"whitelisted title {title!r} not found in events; "
                          "remove it from ORDER_WHITELIST")
        for i in range(1, n_events):
            prev, cur = events[i - 1], events[i]
            if not (isinstance(prev.get("date"), str) and isinstance(cur.get("date"), str)):
                continue
            if cur["date"] < prev["date"] and cur.get("title") not in ORDER_WHITELIST:
                fail("d", f"events[{i}] ({cur.get('title')!r}, {cur['date']}) is dated before "
                          f"events[{i - 1}] ({prev.get('title')!r}, {prev['date']})")
    print(f"(d) event dates non-decreasing ... "
          f"{'OK' if len(errors) == before else 'FAILED'} "
          f"({len(ORDER_WHITELIST)} whitelisted exceptions)")

    # --- (e) event dates match EN timeline positionally ------------------------
    before = len(errors)
    if counts_ok:
        titles = [ev.get("title") for ev in events if isinstance(ev, dict)]
        for title in EN_LABEL_WHITELIST:
            if title not in titles:
                fail("e", f"whitelisted title {title!r} not found in events; "
                          "remove it from EN_LABEL_WHITELIST")
        for i, ev in enumerate(events):
            en_cell, en_line = columns["EN"][i]
            if ev.get("date") == en_cell:
                continue
            expected_label = EN_LABEL_WHITELIST.get(ev.get("title"))
            if expected_label is None:
                fail("e", f"events[{i}] ({ev.get('title')!r}) date {ev.get('date')!r} != "
                          f"EN timeline row {i + 1} date {en_cell!r} (TIMELINE.md:{en_line})")
            elif en_cell != expected_label:
                fail("e", f"events[{i}] ({ev.get('title')!r}): EN timeline row {i + 1} shows "
                          f"{en_cell!r}, expected whitelisted label {expected_label!r}")
    print(f"(e) event dates match EN timeline ... "
          f"{'OK' if len(errors) == before else 'FAILED'} "
          f"({len(EN_LABEL_WHITELIST)} whitelisted label mappings)")

    # --- verdict ----------------------------------------------------------------
    print()
    if errors:
        print(f"VALIDATION FAILED — {len(errors)} problem(s):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
