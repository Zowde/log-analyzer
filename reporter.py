def print_report(report: dict) -> None:
    print("\n===== Log Analysis Report =====\n")

    print(f"Total lines:     {report['total']}")
    print(f"Valid entries:   {report['valid']}")
    print(f"Invalid entries: {report['invalid']}")

    print("\nSeverity distribution:\n")

    for level, count in report["counts"].items():
        percentage = report["percentages"][level]

        print(f"{level:<10} {count:>8} ({percentage:.2f}%)")