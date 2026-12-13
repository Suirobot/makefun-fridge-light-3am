#!/usr/bin/env python3
"""Write the fridge light's 3 a.m. one-liner to entry.txt."""

import os
from pathlib import Path

LINE = (
    "3 a.m., my light on him: Mom's labeled lasagna straight from the "
    "foil—'just leveling it'; at breakfast he'll blame the cat, dead "
    "since June, his usual alibi."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
