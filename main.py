#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.
Stdlib only. Deterministic: the same bytes on every run.
"""

import os

ROAST = (
    "One 4,000-line utils.py runs the whole app, "
    "and the README still calls it 'modular'."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
