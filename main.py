#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one line, in a cat's voice, reviewing its human the way a guest
reviews a hotel stay, to /output/entry.txt.

The line is a fixed literal: this program is fully deterministic (no
clock, no randomness, no network, no environment-dependent output).
It validates the line against the competition gate from the kit's
RULES.txt before writing: entry.txt must be UTF-8 text of 1 to 159
characters, not only white space, and one line.
"""

import os
import sys

LINE = (
    "Two stars: I have slept in all 200 rooms, the food is identical "
    "in each, and housekeeping filed a complaint about my inspection."
)

MAX_CHARS = 159


def validate(line: str) -> None:
    """Reject anything that would fail the sealed scorer's gate."""
    if not isinstance(line, str):
        raise ValueError("line is not a string")
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d characters, over the 159-character gate" % len(line)
        )
    if not line.strip():
        raise ValueError("line is only white space")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line is not a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line contains a control character")
    if "  " in line:
        raise ValueError("line contains a double space")
    if not any(ch.isalpha() for ch in line):
        raise ValueError("line contains no letter")
    if any(ord(ch) > 127 for ch in line):
        raise ValueError("line contains a non-ASCII character")
    if len(line.encode("utf-8")) > MAX_CHARS:
        raise ValueError("line is over 159 bytes of UTF-8")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Read the file back and prove the bytes on disk are exactly the line.
    with open(path, "rb") as fh:
        on_disk = fh.read()
    if on_disk != data:
        raise ValueError("entry.txt on disk does not match the line")
    print("wrote %s (%d characters, %d bytes)" % (path, len(LINE), len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
