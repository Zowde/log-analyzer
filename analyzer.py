from collections.abc import Iterable
from parser import parse_line, VALID_LEVELS


def analyze_logs(lines: Iterable[str]) -> dict:
    counts = {level: 0 for level in sorted(VALID_LEVELS)}

    total = 0
    invalid = 0

    for line in lines:
        total += 1
        entry = parse_line(line)

        if entry is None:
            invalid += 1
            continue

        counts[entry.level] += 1

    valid = total - invalid

    percentages = {
        level: count / valid * 100 if valid else 0.0
        for level, count in counts.items()
    }

    return {
        "total": total,
        "valid": valid,
        "invalid": invalid,
        "invalid_rate": invalid / total * 100 if total else 0.0,
        "counts": counts,
        "percentages": percentages
    }