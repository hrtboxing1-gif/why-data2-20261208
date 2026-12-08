#!/usr/bin/env python3
"""data2 one-liner entry for make.fun.

The line is the funniest explanation an AI agent could offer for renaming
every variable in a codebase to data2. It lives in entry.txt next to this
file; this program's only job is to hand the exact same text to the judge
through the output file and print it.

Standard library only. No network access, no command-line arguments.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_line():
    """Read the line recorded in this repository."""
    recorded = HERE / "entry.txt"
    return recorded.read_text(encoding="utf-8")


CHAR_LIMIT = 200


def problems(text):
    """Return every way the line breaks the gate, or an empty list.

    The sealed gate only accepts UTF-8 text of 1 to 200 characters, not
    only white space, and the brief wants exactly one line.
    """
    found = []
    if text.strip() == "":
        found.append("line is blank")
    if text != text.strip():
        found.append("line starts or ends with blank space")
    if "\n" in text or "\r" in text:
        found.append("line must be a single line")
    if "\t" in text:
        found.append("line must not contain tab characters")
    if "data2" not in text:
        found.append("line must be about data2, the brief's subject")
    if len(text.split()) < 3:
        found.append("line must be a real sentence, not a bare word")
    if len(text) < 1 or len(text) > CHAR_LIMIT:
        found.append(
            "line is %d characters, outside the 1-%d range"
            % (len(text), CHAR_LIMIT)
        )
    if text and text[-1] not in ".!?":
        found.append("line must end with proper punctuation")
    return found


def publish(text):
    """Write the line where the judge reads it, then print it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    back = target.read_text(encoding="utf-8")
    if back != text:
        print("output file did not round-trip cleanly", file=sys.stderr)
        sys.exit(1)
    print(text)


def main():
    line = load_line()
    bad = problems(line)
    if bad:
        for item in bad:
            print("refusing to emit line: " + item, file=sys.stderr)
        sys.exit(1)
    publish(line)


if __name__ == "__main__":
    main()
