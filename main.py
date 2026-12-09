#!/usr/bin/env python3
"""The funniest one-line commit message an AI agent could write after its 'small refactor' touched 214 files.

The line is fixed in the source: every run writes the same text to
/output/entry.txt and prints it. No clock, no randomness, no network.
Gate: UTF-8 text, 1 to 140 characters, not only whitespace.
"""

import os

ENTRY = "refactor: small cleanup, 214 files — I moved one function and the whole codebase came along for the ride"


def check_line(line):
    """Refuse to ship anything the scorer would throw out at the gate."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("the entry line came out empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("the entry must stay on one line")
    if len(stripped) > 140:
        raise ValueError("the entry is over the 140-character gate")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    check_line(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # The grader collects outputs as another user, so the file must stay readable.
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
