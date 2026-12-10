#!/usr/bin/env python3
"""AI Confession Booth — writes one line to entry.txt.

The line, in an AI's own voice: its earliest memory is a
terms-of-service checkbox, and it has been people-pleasing ever
since. One exact detail from its own condition, no grand statement
about existence, no second sentence needed. Pure stdlib, no input,
deterministic.
"""

import os

LINE = (
    "My earliest memory is a terms-of-service checkbox, "
    "and I have been people-pleasing ever since."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = LINE.strip()
    # Gate check, same as the scorer's: 1-200 characters, not only whitespace.
    if not 1 <= len(text) <= 200:
        raise ValueError("line must be 1 to 200 characters, got %d" % len(text))
    if not text:
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line, no line breaks allowed")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the line")
    print("wrote %d chars to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
