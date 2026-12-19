# Python Log Analyzer

A memory-efficient command-line tool for analyzing server log files using Python.

## Features

- Line-by-line log processing using generators.
- Timestamp and severity validation.
- Detection and counting of malformed log entries.
- Severity distribution and percentage calculations.
- File error handling.
- Unit and end-to-end tests.

## Architecture

| Module | Responsibility |
|---|---|
| `reader.py` | Reads log files line by line |
| `parser.py` | Validates and parses log entries |
| `analyzer.py` | Calculates statistics |
| `reporter.py` | Displays analysis results |
| `main.py` | Coordinates the application |

### Data Flow

```text
main.py → reader (yields one line at a time) → analyzer → parser (per line) → report dict → reporter → terminal
```

The analyzer returns plain data and the reporter only prints it, so the output format can change without touching the analysis logic.

### Project Structure

```text
log-analyzer/
├── main.py            # CLI entry point
├── reader.py          # Lazy file reading
├── parser.py          # Line validation → LogEntry
├── analyzer.py        # Counts and percentages
├── reporter.py        # Terminal output
├── server.log         # Sample log file
├── requirements.txt
└── tests/
    ├── test_reader.py
    ├── test_parser.py
    ├── test_analyzer.py
    └── test_main.py
```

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

## Example Output

```text
===== Log Analysis Report =====

Total lines:     9
Valid entries:   8
Invalid entries: 1
Invalid rate:    11.11%

Severity distribution:

CRITICAL          0 (0.00%)
DEBUG             0 (0.00%)
ERROR             2 (25.00%)
INFO              4 (50.00%)
WARNING           2 (25.00%)
```

Note: the **invalid rate** is calculated from **all lines**, while **severity percentages** are calculated from **valid entries only**.

## Supported Log Format

```text
2026-12-15 10:00:15 ERROR Database connection failed
```

Supported severity levels: DEBUG, INFO, WARNING, ERROR, CRITICAL.

A line is counted as **invalid** (and skipped) when:

- It does not contain all four fields: date, time, level and message.
- The level is not one of the supported severity levels.
- The date or time does not match `YYYY-MM-DD HH:MM:SS` or is not a real date or time.

## Error Handling

If the file cannot be opened (for example, it does not exist) or is not valid UTF-8, the tool prints an error message instead of crashing:

```text
Error: [Errno 2] No such file or directory: 'missing.log'
```

| Exit code | Meaning |
|---|---|
| `0` | Analysis completed successfully |
| `1` | File or encoding error |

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
- Timestamps are validated but not yet used in the analysis.
- Severity levels are listed alphabetically, not by severity.

## Future Ideas

- Filter logs by time range.
- Count errors per hour or day.
- Export reports as JSON or CSV.
- Order severity levels from DEBUG to CRITICAL.

## Project Status

Initial implementation completed and all automated tests pass.
