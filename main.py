"""One-line entry for make.fun: copies entry.txt into the output directory. Revised for clarity."""
import os
from pathlib import Path

def main():
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").strip()
    if not text:
        raise SystemExit("entry.txt is empty")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # A single-line entry stays a single line: no extra blank lines added.
    payload = text + "\n"
    (out_dir / "entry.txt").write_text(payload, encoding="utf-8")

if __name__ == "__main__":
    main()
