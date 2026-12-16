#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M.

Writes one cat text message to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Built to the published judge criteria, in order:
1. A text from the cat to its human at 3 A.M.: timestamped
   3:03am, sent minutes after the cat stepped on the phone.
2. Funny: the cat has read the human's 2:58 search history
   and answers it with a supervision verdict.
3. Human: lowercase, clipped, texting shorthand, no stiff
   setup -- the way a real 3 A.M. message reads.
4. Original: not feed-me, not zoomies, not a knocked glass;
   the cat auditing the human's search about the cat.
5. Specific and dry: two exact timestamps, one quoted
   search, twist in the final clause, nothing after it.
"""

import os
import sys

ENTRY = (
    "3:03am. stepped on your phone, saw you googled 'why does "
    "my cat stare at me' at 2:58. someone here has to "
    "supervise you."
)

MAX_CHARS = 120


def validate(text):
    """Check the gate locally: 1-120 chars, not blank, one line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Judge criteria 1, 4 and 5: keep both timestamps, the
    # quoted search and the supervision twist intact; a future
    # edit that drops any of them fails here instead of quietly
    # weakening the entry.
    for marker in ("3:03am", "why does my cat stare at me", "2:58"):
        if marker not in text:
            raise ValueError(f"entry is missing scene detail: {marker}")
    if not text.endswith("someone here has to supervise you."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
