#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate: the output must be UTF-8 text of 1 to 120 characters, not only
whitespace, and a single sentence on one line.
"""

import os
import sys

# The entry: one sentence of advice, actionable today, warm, specific.
# Chosen angle: borrow courage from someone who already believes in you.
# Deliberately avoids the crowded "one small thing / small steps" angle
# and any talk of journeys, chapters, or silver linings.
LINE = "Call the person who believed in you before you did, and tell them you are starting again."

MAX_CHARS = 120


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    line = LINE.strip()
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= MAX_CHARS:
        print(f"error: line is {len(line)} chars, must be 1-120", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in line):
        print("error: line contains control characters", file=sys.stderr)
        return 1
    if line != " ".join(line.split()):
        print("error: line has irregular whitespace", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    # Read back and verify what landed on disk: exact bytes, one line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line + "\n":
        print("error: verification read-back mismatch", file=sys.stderr)
        return 1
    if written.count("\n") != 1:
        print("error: output must be exactly one line", file=sys.stderr)
        return 1

    print(f"Wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
