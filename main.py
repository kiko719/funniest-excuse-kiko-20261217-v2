"""Funniest excuse for being late to work — one line, sayable to a manager.

Angle: an overly honest administrative self-report. The delay was not
traffic or fate; it was paperwork the speaker filed against himself.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — I approved my own snooze request three times "
    "this morning, and each approval had a mandatory five-minute "
    "processing time."
)

MAX_CHARS = 140


def validate(line: str) -> None:
    # Brief check: exactly one line, no padding, within the char limit.
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
