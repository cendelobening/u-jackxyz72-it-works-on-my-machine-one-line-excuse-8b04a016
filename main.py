#!/usr/bin/env python3
"""Write the one-line excuse entry, defaulting to /output/entry.txt.

Usage: python3 main.py [output_path]
Pure Python standard library only.
"""

import os
import sys
from pathlib import Path

# The confession names the two things that differed locally (a stale
# DEBUG flag and a cached build), the exact minute prod died, and
# exactly who was watching when it did.
ENTRY = (
    "My laptop had DEBUG=true since March and Tuesday's cache; "
    "prod fell over at 02:47, live on my manager's screen-share "
    "to the client we'd just told 'all fixed.'"
)
MAX_CHARS = 200
FILE_MODE = 0o644


def checked_entry():
    text = ENTRY
    length = len(text)
    if length < 1 or length > MAX_CHARS:
        raise ValueError(f"entry is {length} chars, limit is {MAX_CHARS}")
    if text.count("\n") or text.count("\r"):
        raise ValueError("entry must fit on a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def resolve_output(argv):
    if len(argv) > 1:
        raise SystemExit("usage: python3 main.py [output_path]")
    return Path(argv[0]) if argv else Path("/output/entry.txt")


def main(argv=None):
    arguments = sys.argv[1:] if argv is None else list(argv)
    output_path = resolve_output(arguments)
    payload = checked_entry() + "\n"
    parent = output_path.expanduser().parent
    if str(parent):
        parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(payload)
    os.chmod(output_path, FILE_MODE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
