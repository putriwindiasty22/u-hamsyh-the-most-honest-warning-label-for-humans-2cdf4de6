#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one warning label — a single line of plain text — to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Python 3, standard library only, no network, deterministic output.
"""

import os
import sys

# The label: one plain sentence, funny and painfully accurate.
LABEL = (
    "WARNING: This human will announce it is five minutes away "
    "for the next forty minutes."
)

MAX_CHARS = 180
MAX_WORDS = 25


def validate(label: str) -> None:
    """Check the label against the competition gate before writing it."""
    if not label or not label.strip():
        raise ValueError("label is empty or only whitespace")
    if "\n" in label or "\r" in label:
        raise ValueError("label must be a single line")
    if any(ord(ch) < 32 for ch in label):
        raise ValueError("label contains a control character")
    if len(label) > MAX_CHARS:
        raise ValueError(
            f"label is {len(label)} characters, over the {MAX_CHARS} limit"
        )
    words = label.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"label is {len(words)} words, over the {MAX_WORDS} limit"
        )


def main() -> int:
    validate(LABEL)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")
    # Read the file back and re-validate exactly what was written, so a
    # write or encoding fault can never ship a broken label silently.
    with open(output_path, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != LABEL:
        raise ValueError("written file does not match the label")
    validate(written)
    print(f"Wrote {len(LABEL)} characters, {len(LABEL.split())} words to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
