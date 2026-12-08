#!/usr/bin/env python3
"""Entry for make.fun's "The Office One-Liner Open" bounty.

Writes one short joke about office life to /output/entry.txt. The joke
turns on a meeting: the one honest sentence ever said in one earns the
room a follow-up meeting to discuss it.
"""

import os

LINE = (
    "My manager opened the meeting by saying it could've been an email. "
    "It was the most honest thing ever said in that room, so we scheduled "
    "a follow-up to discuss it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
