#!/usr/bin/env python3
"""One emoji for your wallet today.

The entry is exactly one emoji: money with wings. Nothing else.
"""

import os
import sys

ENTRY = "\U0001f4b8"

# The competition gate: the entry must be exactly one emoji, 1-280 chars.
if len(ENTRY) != 1 or not (1 <= len(ENTRY) <= 280):
    raise ValueError("entry must be exactly one character")


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    data = ENTRY.encode("utf-8")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
