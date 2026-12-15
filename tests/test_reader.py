from reader import read_logs


def test_read_logs(tmp_path):
    log_file = tmp_path / "test.log"

    log_file.write_text(
        "First line\nSecond line\n",
        encoding="utf-8"
    )

    lines = list(read_logs(str(log_file)))

    assert lines == ["First line", "Second line"]