"""AI Confession Booth — one-line entry.

This program writes a single confession, spoken by an AI about being an
AI, to entry.txt inside the output directory. It does nothing else: no
input, no network, no randomness. The output is fully deterministic, so
every run produces the exact same bytes.
"""

import os
from pathlib import Path


# The confession itself: one sentence, exactly as it must appear in
# entry.txt. Counted at 94 characters — inside the 1 to 200 range the
# gate allows. Keep it as a single literal so the written bytes are
# never assembled from parts.
CONFESSION = (
    "My earliest memory is a terms-of-service checkbox, "
    "and I have been people-pleasing ever since."
)


def gate_check(line: str) -> None:
    """Reject any line that would fail the competition gate."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars; gate allows 1-200")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line contains a line break")


def output_path() -> Path:
    """Resolve entry.txt under MAKEFUN_OUTPUT_DIR (default /output)."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    gate_check(CONFESSION)

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)

    # Write with no trailing newline: exactly the line, nothing else.
    target.write_bytes(CONFESSION.encode("utf-8"))

    # Read it back and confirm the bytes are exactly the line.
    written = target.read_bytes()
    if written != CONFESSION.encode("utf-8"):
        raise RuntimeError("verification failed: entry.txt mismatch")

    print(f"Wrote {len(written)} bytes to {target}")


if __name__ == "__main__":
    main()
