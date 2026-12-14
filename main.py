"""Emit the taste-of-home entry line into the grader's output folder."""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"


def load_line() -> str:
    text = SOURCE.read_text(encoding="utf-8")
    lines = [part.strip() for part in text.splitlines() if part.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry.txt must hold exactly one line, found {len(lines)}")
    return lines[0]


def main() -> int:
    raw_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    line = load_line()
    out_dir = Path(raw_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        print("verification failed: output does not match entry line", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
