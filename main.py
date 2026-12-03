#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review is a fixed, hand-written text: about 20 words, a clear feline
grievance (the lap replaced by a standing desk) and a punchline that lands.
Deterministic: no randomness, no network, no input files. The gate allows
1-130 UTF-8 characters; this text is 128 characters.
"""

import os
import sys

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 He traded my lap for a standing desk. "
    "I supervise from his keyboard, deleting meetings one paw at a time. "
    "Zero naps given."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")

    text = REVIEW
    # Gate self-check: 1-130 characters, not only whitespace.
    if not (1 <= len(text) <= 130) or not text.strip():
        print(f"entry fails gate: {len(text)} chars", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    print(f"wrote {out_path}: {len(text)} chars, {len(text.split())} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
