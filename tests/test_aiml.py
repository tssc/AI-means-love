"""Tests for tools/aiml.py against the real data/events.json."""

import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
AIML = REPO / "tools" / "aiml.py"
DATA = json.loads((REPO / "data" / "events.json").read_text(encoding="utf-8"))
COUNT = DATA["count"]


def run(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(AIML), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )


def test_stats_total_matches_count():
    result = run("stats")
    assert result.returncode == 0
    assert f"Total entries: {COUNT}" in result.stdout
    assert f"(count 字段: {COUNT})" in result.stdout


def test_search_cursor_hits_2026_11_13():
    result = run("search", "Cursor")
    assert result.returncode == 0
    assert "2026-11-13" in result.stdout
    assert "Cursor 公布安全事件调查" in result.stdout


def test_search_case_insensitive():
    result = run("search", "cursor")
    assert result.returncode == 0
    assert "2026-11-13" in result.stdout


def test_list_year_2026():
    result = run("list", "--year", "2026")
    assert result.returncode == 0
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    assert len(lines) > 0
    assert all(line.startswith("2026") for line in lines)
    expected = sum(1 for e in DATA["events"] if e["date"].startswith("2026"))
    assert len(lines) == expected


def test_list_era_filter():
    result = run("list", "--era", "个人智能体时代")
    assert result.returncode == 0
    lines = [line for line in result.stdout.splitlines() if line.strip()]
    expected = sum(1 for e in DATA["events"] if e["era"] == "个人智能体时代")
    assert len(lines) == expected


def test_list_english_titles():
    result = run("list", "--year", "1950", "--lang", "en")
    assert result.returncode == 0
    assert "The Turing Test" in result.stdout


def test_show_first_entry():
    result = run("show", "1")
    assert result.returncode == 0
    assert "图灵测试提出" in result.stdout
    assert "1950-10" in result.stdout


def test_show_by_date():
    result = run("show", "2026-11-13")
    assert result.returncode == 0
    assert "Cursor" in result.stdout


def test_show_out_of_range_fails():
    result = run("show", str(COUNT + 1))
    assert result.returncode != 0


def test_export_csv_line_count():
    result = run("export", "--format", "csv")
    assert result.returncode == 0
    lines = result.stdout.splitlines()
    assert lines[0] == "date,title,era,summary,title_en,summary_en"
    assert len(lines) == COUNT + 1


def test_export_md_table():
    result = run("export", "--format", "md")
    assert result.returncode == 0
    lines = result.stdout.splitlines()
    assert lines[0].startswith("| date | title |")
    assert len(lines) == COUNT + 2  # header + separator + entries


def test_export_to_file(tmp_path):
    out = tmp_path / "events.csv"
    result = run("export", "--format", "csv", "--out", str(out))
    assert result.returncode == 0
    assert len(out.read_text(encoding="utf-8").splitlines()) == COUNT + 1
