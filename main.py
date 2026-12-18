#!/usr/bin/env python3
"""The Fridge at Midnight: writes one funny line about the scene.

The program writes exactly one sentence to the entry file. The
authoritative destination is $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set, otherwise /output/entry.txt. A best-effort copy is
also dropped next to the working directory for local inspection, but
a read-only working directory must never fail the run.
"""

import os

LINE = (
    "I only opened the fridge at midnight to check whether the "
    "leftovers I'd rejected at dinner had filed an appeal — "
    "the cake had, and it was winning."
)


def write_line(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_line(os.path.join(output_dir, "entry.txt"))
    try:
        write_line(os.path.join(os.getcwd(), "entry.txt"))
    except OSError:
        pass
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
