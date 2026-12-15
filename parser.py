from dataclasses import dataclass
from datetime import datetime


VALID_LEVELS = {
    "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
}


@dataclass
class LogEntry:
    timestamp: datetime
    level: str
    message: str


def parse_line(line: str) -> LogEntry | None:
    parts = line.split(maxsplit=3)

    if len(parts) != 4:
        return None

    date, time, level, message = parts

    if level not in VALID_LEVELS:
        return None

    try:
        timestamp = datetime.strptime(
            f"{date} {time}",
            "%Y-%m-%d %H:%M:%S"
        )
    except ValueError:
        return None

    return LogEntry(timestamp, level, message)