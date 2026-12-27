"""Write the final one-liner entry for the New Year's Day out-of-office bounty.

The entry is a single fixed line; running this module writes it, plus a
trailing newline, to /output/entry.txt.
"""

import os

LINE = "Out for New Year's Day, back Monday — you and this auto-reply both worked January 1, and only one of you is getting promoted."


OUTPUT_PATH = "/output/entry.txt"


def write_entry(path=OUTPUT_PATH):
    """Write the final entry line to *path*, creating parent dirs as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()
