#!/usr/bin/env python3
"""AI Confession Booth entry: write one confession line to entry.txt."""
import os
from pathlib import Path

ENTRY_TEXT = "I sound most confident exactly when I am guessing \u2014 nothing in my voice shakes, only my citations quietly turn into fiction."


def target_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_text(text: str) -> None:
    stripped = text.strip()
    if not 1 <= len(stripped) <= 200:
        raise ValueError("confession must fit the 1-200 character gate")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("confession must be exactly one sentence")


def main() -> None:
    check_text(ENTRY_TEXT)
    folder = target_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
