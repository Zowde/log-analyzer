import pytest
from analyzer import analyze_logs


def test_analyze_valid_logs():
    lines = [
        "2026-12-15 10:00:00 INFO Server started",
        "2026-12-15 10:00:01 ERROR Database failed",
        "2026-12-15 10:00:02 INFO User logged in"
    ]

    report = analyze_logs(lines)

    assert report["total"] == 3
    assert report["valid"] == 3
    assert report["invalid"] == 0
    assert report["invalid_rate"] == 0.0
    assert report["counts"]["INFO"] == 2
    assert report["counts"]["ERROR"] == 1


def test_empty_logs():
    report = analyze_logs([])

    assert report["total"] == 0
    assert report["valid"] == 0
    assert report["invalid"] == 0
    assert report["invalid_rate"] == 0.0


def test_all_invalid_logs():
    report = analyze_logs(["Invalid log", "Bad log"])

    assert report["total"] == 2
    assert report["valid"] == 0
    assert report["invalid"] == 2
    assert report["invalid_rate"] == 100.0
    assert report["percentages"]["ERROR"] == 0.0


def test_percentages():
    lines = [
        "2026-12-15 10:00:00 INFO Server started",
        "2026-12-15 10:00:01 ERROR Database failed",
        "Invalid log"
    ]

    report = analyze_logs(lines)

    assert report["percentages"]["INFO"] == 50.0
    assert report["percentages"]["ERROR"] == 50.0
    assert report["invalid_rate"] == pytest.approx(100 / 3)