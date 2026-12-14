"""The Honest Excuse: write one deadline excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry it's late — I did the easy 90% on Monday, then spent "
    "three days avoiding the one awkward email that would have "
    "finished the other 10%."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
