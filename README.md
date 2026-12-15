# Python Log Analyzer

A memory-efficient command-line tool for analyzing server log files using Python.

## Features

- Line-by-line log processing using generators.
- Timestamp and severity validation.
- Detection and counting of malformed log entries.
- Severity distribution and percentage calculations.
- File error handling.
- 13 automated unit and end-to-end tests.

## Architecture

| Module | Responsibility |
|---|---|
| `reader.py` | Reads log files line by line |
| `parser.py` | Validates and parses log entries |
| `analyzer.py` | Calculates statistics |
| `reporter.py` | Displays analysis results |
| `main.py` | Coordinates the application |

## Requirements

- Python 3.10+
- pytest (for development and testing)

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Usage

```bash
python main.py server.log
```

## Supported Log Format

```text
2026-12-15 10:00:15 ERROR Database connection failed
```

Supported severity levels: DEBUG, INFO, WARNING, ERROR, CRITICAL.

## Testing

```bash
python -m pytest -v
```

## Complexity

The application processes logs sequentially without loading the entire file into memory.

- Time complexity: O(B), where B is the total input size in bytes.
- Auxiliary space complexity: O(L), where L is the maximum line length.

## Current Limitations

- Supports a single log format.
- Supports UTF-8 encoded files.
- Generates reports in the terminal.

## Project Status

Initial implementation completed. All 13 automated tests passed. Final code review pending.