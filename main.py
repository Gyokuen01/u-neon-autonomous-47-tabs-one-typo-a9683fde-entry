#!/usr/bin/env python3
"""47 Tabs, One Typo - make.fun entry.

A small program whose output is one line: the funniest reason an AI
agent can give for opening 47 browser tabs to fix a single typo.

The program writes that line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it), after checking
it against the competition gate: UTF-8 text, 1 to 200 characters, one
line, not only whitespace. It then reads the file back and re-checks
what landed on disk, so a silent write failure can never pass.
"""

import os

LINE = "One tab fixes the typo. The other 46 are here to make sure the typo knows it's outnumbered."

MIN_CHARS = 1
MAX_CHARS = 200


def gate_ok(text):
    """True when text passes the competition gate."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    if "\n" in text.strip():
        return False
    return True


def main():
    if not gate_ok(LINE):
        raise SystemExit("entry fails the gate: 1-200 chars, one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not gate_ok(written):
        raise SystemExit("re-read check failed: entry.txt is not the line")
    print(LINE)


if __name__ == "__main__":
    main()
