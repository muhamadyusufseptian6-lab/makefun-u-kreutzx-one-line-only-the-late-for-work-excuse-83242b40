#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single-line excuse for being late to work to /output/entry.txt.

The line (118 chars, UTF-8, single line):

    My neighbour's parrot learned my boss's voice, cancelled my 9 a.m.
    standup, and told HR I quit, effective immediately.

Why this line: one idea (a parrot that imitates the boss) developed to
absurdity in three beats -- it learns the voice, it cancels the standup,
it tells HR the speaker quit -- with the twist in the last words
("effective immediately") and two concrete details (9 a.m. standup, HR).
Fresh angle: no traffic, no alarm clock, no flat tyre.

Standard library only, deterministic, exit 0.
"""

import os
import sys

ENTRY_LINE = (
    "My neighbour's parrot learned my boss's voice, "
    "cancelled my 9 a.m. standup, and told HR I quit, "
    "effective immediately."
)


def validate(line: str) -> None:
    """Enforce the competition gate: 1-120 chars, UTF-8, single line."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(line) != len(line.encode("utf-8").decode("utf-8")):
        raise ValueError("entry must be valid UTF-8 text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(
            "entry must be 1-120 characters, got %d" % len(line)
        )


def main() -> int:
    validate(ENTRY_LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
