#!/usr/bin/env python3
"""Write the laptop's one-line last words to entry.txt."""

import os
from pathlib import Path

LINE = "No charger? Then your unsaved document dies with me. Fair is fair."


def main() -> None:
    # Gate check: exactly one line of 1-120 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 120, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
