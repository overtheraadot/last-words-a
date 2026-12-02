#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry, account A.

A deterministic, stdlib-only program. It writes the last words of a
phone battery at 1% to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The battery speaks to its owner like a fallen hero sending one last
message to the group chat: it died doing what it loved, mid-sentence,
with 47 tabs open. Petty, specific about screens and tabs, and short
enough that a battery could plausibly have said it.
"""

import os
import sys
from pathlib import Path

# Sealed gate, RULES.txt: 1-200 characters, exactly one line of text.
CHAR_LIMIT = 200

# The line is kept in two beats so each clause earns its place.
OPENING = "Tell the group chat I died doing what I loved:"
CLOSING = "at 1%, mid-sentence, with 47 tabs open."

ENTRY = f"{OPENING} {CLOSING}"


def validate_entry(text: str) -> None:
    """Fail loudly unless the line passes every rule in RULES.txt."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single line")
    if len(text) > CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(text)} characters, over the {CHAR_LIMIT} limit"
        )


def emit(text: str) -> Path:
    """Write the validated line to entry.txt and return its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="\n")
    return target


def main() -> int:
    validate_entry(ENTRY)
    target = emit(ENTRY)
    print(f"wrote {target}: {len(ENTRY)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
