#!/usr/bin/env python3
"""Aica Snooze Excuse - one-sentence make.fun entry."""
import os
from pathlib import Path

LINE = "Please, just five more minutes — I was mid-dream being promoted to a person who wakes up on time, and quitting now would look terrible on my review."

MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the contest gate: one sentence, 1..MAX_CHARS, no padding."""
    assert 1 <= len(line) <= MAX_CHARS, f"line must be 1..{MAX_CHARS} chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip(), "line must not have leading/trailing whitespace"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
