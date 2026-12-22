import argparse
import sys

from reader import read_logs
from analyzer import analyze_logs
from reporter import print_report


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Memory-efficient log analyzer"
    )

    parser.add_argument("file_path", help="Path to log file")
    args = parser.parse_args()

    try:
        report = analyze_logs(read_logs(args.file_path))
        print_report(report)

    except (OSError, UnicodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())