"""Hand a one-line entry to the make.fun grader."""
import os
from pathlib import Path

ENTRY_FILE = "entry.txt"


def fetch_line():
    base = Path(__file__).resolve().parent
    raw = (base / ENTRY_FILE).read_text(encoding="utf-8")
    return raw.strip()


def drop_line(line):
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / ENTRY_FILE).write_text(line + "\n", encoding="utf-8")


def main():
    line = fetch_line()
    if not line:
        raise SystemExit("entry file is empty")
    drop_line(line)


if __name__ == "__main__":
    main()
