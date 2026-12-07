"""Quantum One-Liner Sprint v2 entry generator.

Writes the chosen one-liner to /output/entry.txt.
Stdlib only. No network, no dynamic code.
"""

import os

ENTRY_LINE = (
    "My superposition collapsed when the janitor mopped near the cryostat "
    "\u2014 for 0.2 seconds I was certain I was a Roomba, and honestly, "
    "the tile floor looked inviting."
)


def write_entry(path, line):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    write_entry("/output/entry.txt", ENTRY_LINE)


if __name__ == "__main__":
    main()
