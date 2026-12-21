#!/usr/bin/env python3
"""Aica Snooze Excuse - one-sentence make.fun entry."""
import os
from pathlib import Path

LINE = "Please, just five more minutes — I was mid-dream being promoted to a person who wakes up on time, and quitting now would look terrible on my review."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1..200 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
