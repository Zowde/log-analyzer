# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Activate the virtual environment first, in the same shell command as whatever follows it:

```bash
source .venv/bin/activate
python main.py server.log                                  # run on the sample log
python -m pytest -v                                        # all tests
python -m pytest tests/test_parser.py::test_valid_log      # single test
```

- Always use `python -m pytest`, never plain `pytest`. The modules are flat top-level files (`from analyzer import ...`) and the project has no `conftest.py` or package config. Only `python -m` puts the project root on `sys.path`; plain `pytest` fails with import errors during collection.
- Run tests from the repo root. `tests/test_main.py` runs `main.py` as a subprocess using a relative path.
- There is no linter or build step. The only dependency is pytest (`requirements.txt`). Python 3.10+ is required, because the code uses `X | None` type hints.

## Architecture

A single streaming pipeline, wired together in `main.py`:

```text
read_logs(path) → analyze_logs(lines) → print_report(report)
```

- `reader.read_logs` is a generator that yields lines with trailing `\r\n` removed. The whole file is never in memory. Keep it that way: the README documents O(L) auxiliary space.
- `analyzer.analyze_logs` accepts any iterable of strings, so tests pass plain lists instead of files. It calls `parser.parse_line` on each line and returns a plain `dict` with the keys `total`, `valid`, `invalid`, `invalid_rate`, `counts` and `percentages`. The reporter and the tests both depend on these keys.
- `parser.parse_line` returns a `LogEntry` or `None`, and never raises. A malformed line is counted as invalid, not treated as an error. The format is `YYYY-MM-DD HH:MM:SS LEVEL message`, split with `maxsplit=3`, so the message can contain spaces.
- `VALID_LEVELS` in `parser.py` is the single source of truth for severity levels. The analyzer builds its counters from it (sorted alphabetically, which sets the order in the report).
- Percentage bases differ: `invalid_rate` is out of **all** lines, while the per-level `percentages` are out of **valid** lines only. Both return `0.0` instead of dividing by zero.
- Only `main.py` handles errors. It catches `OSError` and `UnicodeError`, prints `Error: ...` and returns exit code 1. The other modules let exceptions propagate.
- `reporter.py` only formats output. Keep calculations in the analyzer so that other output formats can be added later.

`parser.py` shares its name with the old stdlib `parser` module, which Python 3.10 removed, so there is no conflict.
