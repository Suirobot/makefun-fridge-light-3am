import os

ENTRY = (
    "3 a.m.: he's eating your labeled birthday lasagna straight from "
    "the foil, whispering 'just leveling it,' and at breakfast he'll "
    "blame the cat—dead since June."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
