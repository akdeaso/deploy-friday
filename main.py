"""Entry for 'One Line, Real Pain: Deploying on a Friday'.

Writes one original line about a Friday deploy to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt,
per the bounty rules). Standard library only.
"""

import os
import sys

ENTRY = (
    "I deployed the badge-reader update Fri 17:01; 214 employees "
    "are locked out, intern Leo is in — until Monday, Leo legally "
    "is the company."
)

MAX_CHARS = 140


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    return text


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n"
    ) as f:
        f.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
