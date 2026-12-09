#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office auto-reply line to entry.txt.
"""

import os

LINE = (
    "I'm out of the office, somewhere with worse Wi-Fi and better sunsets "
    "\u2014 back soon, and I'll miss you. Well, most of you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
