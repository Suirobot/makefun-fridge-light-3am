#!/usr/bin/env python3
"""Write the fridge light's 3 a.m. one-liner (lasagna, dead cat alibi) to entry.txt."""

import os
import tempfile
from pathlib import Path

LINE = (
    "3 a.m., my light on him: Mom's labeled lasagna straight from the "
    "foil—'just leveling it'; at breakfast he'll blame the cat, dead "
    "since June, his usual alibi."
)


def main() -> None:
    # A blank MAKEFUN_OUTPUT_DIR must not silently mean "current directory"
    # (Path("") == Path(".")), which would scatter entry.txt in the wrong place.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured) if configured else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Write atomically via a temp file in the same directory, then rename,
    # so an interrupted run can never leave a truncated entry.txt behind.
    fd, tmp_name = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as tmp_file:
            tmp_file.write(LINE + "\n")
        os.replace(tmp_name, output_dir / "entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
