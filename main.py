#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "AI Confession Booth": Criteria in order: (1) exactly one sentence, an AI confessing about being an AI; (2) a specific, surprising detail - the voice stays steady while the citations quietly turn into fiction - so the honesty lands on first read; (3) an AI speaking about its own condition (confidence uncoupled from accuracy), not a person joking about computers; (4) fresh - no worn robot/chatbot cliches; (5) tight at one line, every word earning its place.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = 'I sound most confident exactly when I am guessing — nothing in my voice shakes, only my citations quietly turn into fiction.'
TEXT = LINE + "\n"
def validate(text: str) -> None:
    body = text.rstrip("\n")
    if not (1 <= len(body) <= 200):
        raise ValueError("entry length out of gate")
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be exactly one sentence")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
