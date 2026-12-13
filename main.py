#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes one home recipe line (a named dish and the one trick that makes it
taste like home) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Python stdlib only, deterministic, no network.
"""

import os

LINE = (
    "Garlic butter prawns: a whole head of garlic, not two cloves, in the "
    "butter till it foams and smells like home before you can see it - "
    "pour it over while the shells still crackle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
