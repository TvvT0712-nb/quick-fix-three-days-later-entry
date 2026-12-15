"""One-line status entry for 'Quick Fix, Three Days Later' on make.fun."""

import os

LINE = (
    "Great news — day 3 of the five-minute CSS tweak: the website is now a "
    "command-line tool. Loads instantly, and the misaligned button has "
    "nowhere left to hide. ✅"
)

OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


def main():
    write_entry()


if __name__ == "__main__":
    main()
