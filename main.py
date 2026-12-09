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
    # Gate: the showdown line must be a single one-liner, 1-120 chars.
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, must be 1-120"
    assert LINE.strip(), "line must not be blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-character one-liner to {path}")


if __name__ == "__main__":
    main()
