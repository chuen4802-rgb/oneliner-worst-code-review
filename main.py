#!/usr/bin/env python3
"""Worst sentence in a code review (final).

Writes a single code-review one-liner to /output/entry.txt.
Deterministic: standard library only, no randomness, no network,
no clock, no input.

Final pick: a reviewer catches the author resolving a comment by
deleting the test, leaving the PR green. It names a review comment,
a test and a green PR, sounds like a real reviewer in one breath,
and its angle (deleting the test to make it green) is fresh rather
than a stock complaint about compiling or machines.
"""

import os

# Final entry, chosen from 8 fresh candidates written in this session.
ENTRY = "You resolved my comment by deleting the test, so technically the PR is green now."

# Gate: entry.txt must be UTF-8 text of 1 to 280 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 280, "entry length out of gate range"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY.strip(), "entry must be a single sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry does not match the final line"


if __name__ == "__main__":
    main()
