from datetime import datetime
from parser import parse_line


def test_valid_log():
    line = "2026-12-15 10:00:15 ERROR Database failed"
    entry = parse_line(line)

    assert entry is not None
    assert entry.level == "ERROR"
    assert entry.message == "Database failed"
    assert entry.timestamp == datetime(2026, 12, 15, 10, 0, 15)


def test_invalid_level():
    line = "2026-12-15 10:00:15 HELLO Database failed"
    assert parse_line(line) is None


def test_invalid_date():
    line = "2026-13-15 10:00:15 ERROR Database failed"
    assert parse_line(line) is None


def test_empty_line():
    assert parse_line("") is None


def test_missing_message():
    line = "2026-12-15 10:00:15 ERROR"
    assert parse_line(line) is None


def test_invalid_format():
    assert parse_line("Invalid log entry") is None