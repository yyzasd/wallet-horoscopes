#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry (v2).

Writes a single-line horoscope for a crypto wallet, forecasting next week,
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The line is judged by a tired degen on laugh first, then whether it rings
painfully true of a real wallet's week, then compression and freshness of
phrasing. So the line is built around one concrete, quotable image — a
wallet falling for a token that rugs it by Friday, and calling that a
situationship — instead of stock astrology ("Mercury retrograde") or stock
trading slang. "Falls for" does double duty: falling in love, and falling
for a scam. The rug is the week's punchline; the situationship is the
wallet refusing to call it what it is.

Standard library only. Deterministic: the same bytes on every run.
Writes only to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` and nowhere else — never
into the repository directory, never a repo-local ``output/`` folder.
"""

import os
import sys

# Next week's horoscope for a crypto wallet, in one line.
# 19 whitespace-separated tokens (18 words plus the em dash), 95 characters
# — inside the 20-word cap and the 1-140 character gate, verified locally.
HOROSCOPE = (
    "Next week your wallet falls for a token that rugs it by Friday \u2014 "
    "it calls this a situationship."
)

ENTRY_FILENAME = "entry.txt"
MAX_WORDS = 20
MAX_CHARS = 140


def main() -> int:
    words = HOROSCOPE.split()
    if len(words) > MAX_WORDS:
        print(f"entry is {len(words)} words, over the {MAX_WORDS}-word cap",
              file=sys.stderr)
        return 1
    if not 1 <= len(HOROSCOPE) <= MAX_CHARS:
        print(f"entry is {len(HOROSCOPE)} characters, outside 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not HOROSCOPE.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(HOROSCOPE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
