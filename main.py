#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to $OUTPUT_DIR/entry.txt
(1-280 UTF-8 chars, one line, no trailing newline).
"""

import os
import sys

LINE = "I asked my AI for a one-line joke; it opened a ticket, escalated it to itself, and closed it as working as intended."


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: entry line is blank", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: entry line has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    encoded = LINE.encode("utf-8")
    if not 1 <= len(encoded) <= 280:
        print(f"error: entry line is {len(encoded)} UTF-8 bytes, must be 1-280", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR")
    if not output_dir:
        output_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(encoded)  # no trailing newline
    print(f"wrote {path} ({len(encoded)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
