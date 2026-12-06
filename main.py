#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Stdlib only; no
network, clock, or randomness.
"""

import os
import sys

LINE = "Thank you for your email. I am currently out of office, having been asked to 'just quickly' 10,000 times. I am now doing nothing, slowly, forever."

MAX_CHARS = 160


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(LINE)}",
              file=sys.stderr)
        return 1
    if LINE.strip() == "":
        print("entry must not be only white space", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
