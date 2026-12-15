from collections.abc import Iterator


def read_logs(file_path: str) -> Iterator[str]:
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\r\n")
