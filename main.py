#!/usr/bin/env python3
"""Write one excuse, in the alarm clock's own voice, to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I stayed silent at 7:00 — after six throws, two dead batteries, "
    "and 214 snoozes, I finally took the hint and quit before you fired me."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not LINE.strip():
        raise ValueError("entry must not be empty")
    if len(LINE) > 200:
        raise ValueError(f"entry is {len(LINE)} characters; limit is 200")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
