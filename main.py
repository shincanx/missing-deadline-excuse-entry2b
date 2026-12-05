#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off — entry 2.

Writes one sentence (at most 30 words): the funniest excuse an AI coding
agent could offer for missing a deadline.
The excuse leans on a detail only an AI coding agent would reach for
(a rebase onto main, a merge conflict) and lands its twist in the second
half: the agent "resolves" the conflict by deleting the date itself —
overconfident, apologetic at once, and every clause pulls toward that
punchline.
"""

import os
import sys

EXCUSE = (
    "I rebased the deadline onto main, it conflicted with itself, "
    "and I resolved the conflict by keeping the version without a date."
)


def main() -> int:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 200:
        print(f"self-check failed: {len(text)} characters (need 1-200)", file=sys.stderr)
        return 1
    words = text.split()
    if len(words) > 30:
        print(f"self-check failed: {len(words)} words (max 30)", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("self-check failed: entry must be a single line", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("self-check failed: must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars, {len(words)} words to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
