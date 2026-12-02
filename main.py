#!/usr/bin/env python3
"""Last Words at One Percent — make.fun entry (account A).

Writes the last words of a phone battery at 1% to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Deterministic, stdlib only.

The battery's dying message to the group chat: it died doing what it
loved, at 1%, mid-sentence, with 47 tabs open. Petty, specific about
screens and tabs, and short enough that a battery could plausibly say it.
"""

import os
import sys
from pathlib import Path

# Gate from RULES.txt: 1-200 characters, exactly one line of plain text.
MAX_LENGTH = 200

# The line is assembled from its beats so each clause earns its place.
BEATS = (
    "Tell the group chat I died doing what I loved:",
    "at 1%, mid-sentence, with 47 tabs open.",
)

LAST_WORDS = " ".join(BEATS)


def main() -> int:
    if not LAST_WORDS.strip():
        raise ValueError("entry is empty")
    if len(LAST_WORDS) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(LAST_WORDS)} chars, over the {MAX_LENGTH} limit"
        )
    if LAST_WORDS.count("\n") or LAST_WORDS.count("\r"):
        raise ValueError("entry must be a single line")

    out_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(LAST_WORDS, encoding="utf-8")
    print(f"wrote {out_file}: {len(LAST_WORDS)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
