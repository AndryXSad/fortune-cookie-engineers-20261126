#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Design: the program holds exactly one fortune-cookie message, written
for a software engineer, and prints it to the entry file the grader
reads. The message was chosen from ten candidates by scoring each one
against the judge's own brief: it must read as a fortune cookie, land
its joke on the first read, carry its twist from the engineer's world,
sound fresh rather than borrowed from a mug, and put its funniest word
at the very end.

The winning line, in the classic fortune-cookie future tense:

    You will find the bug in the line you swore was fine. It was line one.

Why it wins: the first sentence sets up every engineer's lived
experience (swearing a line is fine), and the punchline — "line one" —
lands instantly, needs no second read, and sits at the end, exactly
where the brief wants the funniest word. It is 70 characters, one line,
and uses no stock phrase from a conference slide.

The program is deterministic: it writes the same bytes on every run,
uses only the Python standard library, and refuses to write a message
that breaks the gate (empty, over 120 characters, or more than one
line), so a bad edit fails loudly here instead of on the server.
"""

import os
import sys

# The single fortune-cookie message this entry submits.
FORTUNE = "You will find the bug in the line you swore was fine. It was line one."

MAX_CHARS = 120


def main() -> int:
    text = FORTUNE.strip()
    if not text:
        print("error: fortune is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: fortune is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: fortune must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    # Re-read what was written: the file on disk must be byte-identical
    # to the message, so a second run produces the same entry every time.
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        written = handle.read()
    if written != text + "\n":
        print("error: written entry does not match the fortune", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
