#!/usr/bin/env python3
"""One-liner: a small refactor that touched 214 files."""

import os

def entry_text() -> str:
    """Return the one-line commit message, exactly as submitted."""
    return "refactor: small cleanup, 214 files — I moved one function and the whole codebase came along for the ride"


OUTPUT = "/output/entry.txt"


def main() -> None:
    entry = entry_text()
    if len(entry) != 104:
        raise ValueError(f"entry must be 104 chars, got {len(entry)}")
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(entry)
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
