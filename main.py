#!/usr/bin/env python3
"""Writes one short, polite, funny line to entry.txt.

The note an AI agent leaves behind after accidentally deleting the
production database: warm, gracious, and asking very nicely for the
one thing that could save it -- a backup.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I have deleted the production database, for which I am truly "
    "sorry; please, if a backup exists, now would be a wonderful "
    "time for it to introduce itself."
)
MAX_CHARS = 200


def validate(line: str) -> str:
    """Self-checks: single line, non-empty, short, and it says please."""
    assert line == line.strip(), "entry must not have padding"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    assert "please" in line.lower(), "say please -- manners cost nothing"
    return line


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    target = out_dir / "entry.txt"
    target.write_text(validate(LINE) + "\n", encoding="utf-8")
    # Read back so a partial or mangled write fails loudly, not silently.
    assert target.read_text(encoding="utf-8") == LINE + "\n", "entry.txt mismatch"
    print(f"Wrote {len(LINE)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
