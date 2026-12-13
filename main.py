import os

ENTRY = (
    "3 a.m., my light on him: Mom's labeled lasagna straight from the "
    "foil—'just leveling it'; at breakfast he'll blame the cat, dead "
    "since June, his usual alibi."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
