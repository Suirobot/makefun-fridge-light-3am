"""Fridge light at 3 a.m.: labeled lasagna, leveling it, dead cat alibi."""

import os

LINE = (
    "3 a.m., my light on him: Mom's labeled lasagna straight from the foil"
    "—'just leveling it'; at breakfast he'll blame the cat, dead since June, "
    "his usual alibi."
)


def main():
    """Write the one-liner exactly as judged, no trailing newline."""
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
