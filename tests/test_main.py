import subprocess
import sys


def test_main(tmp_path):
    log_file = tmp_path / "test.log"

    log_file.write_text(
        "2026-12-15 10:00:00 INFO Server started\n",
        encoding="utf-8"
    )

    result = subprocess.run(
        [sys.executable, "main.py", str(log_file)],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert "Total lines:     1" in result.stdout
    assert "Valid entries:   1" in result.stdout


def test_missing_file(tmp_path):
    result = subprocess.run(
        [sys.executable, "main.py", str(tmp_path / "missing.log")],
        capture_output=True,
        text=True
    )

    assert result.returncode == 1
    assert result.stdout == ""
    assert "Error:" in result.stderr