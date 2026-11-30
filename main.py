#!/usr/bin/env python3
"""One Word Monday — entry program.

Writes exactly one word to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the word "unpause" — Monday, in exactly one word.

Why "unpause": the weekend is a pause. Monday unpauses life — the alarm,
the inbox, the meetings all start moving again, whether we like it or not.
It lands the Monday feeling at once, and it is not the first obvious word
anyone would reach for.

Python 3.13 standard library only. No network, no randomness, no input
files: the output is fully deterministic.
"""

import os
import sys

ENTRY = "unpause"

MIN_CHARS = 1
MAX_CHARS = 16


def gate_ok(text: str) -> bool:
    """Mirror of the house gate: 1-16 UTF-8 characters, not only whitespace,
    exactly one word, and no leading/trailing whitespace at all — the file
    must hold the bare word and nothing else."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    if text != text.strip():
        return False
    if len(text.split()) != 1:
        return False
    return True


def main() -> int:
    if not gate_ok(ENTRY):
        print(f"entry fails gate: {ENTRY!r}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)

    # Verify the bytes on disk, exactly as the grader will read them.
    with open(path, "rb") as fh:
        on_disk = fh.read()
    if on_disk != data:
        print("verification failed: bytes on disk differ", file=sys.stderr)
        return 1
    if not gate_ok(on_disk.decode("utf-8")):
        print("verification failed: bytes on disk fail gate", file=sys.stderr)
        return 1

    print(f"wrote {len(data)} bytes to {path}: {ENTRY!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
