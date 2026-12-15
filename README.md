# Python Log Analyzer

A lightweight command-line tool for analyzing log files efficiently using Python.

## Project Goals

- Process large log files without loading the entire file into memory.
- Count log entries by severity level.
- Calculate severity distribution percentages.
- Detect and report malformed log entries.
- Generate a summary report in the terminal.

## Architecture

- `main.py` — Application entry point and orchestration.
- `reader.py` — Buffered file reading.
- `parser.py` — Log parsing and validation.
- `analyzer.py` — Statistics and aggregation.
- `reporter.py` — Report generation.
- `tests/` — Automated tests.

## Technologies

Python, Linux, Git, GitHub.

## Project Status

Under development.