#!/usr/bin/env python3
"""What You'd Do With Your Last $100 -- entry program.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line: my last $100 buys my brother a $92 pair of work boots, because
his soles flap when it rains and he's too proud to ask.

Why this line, against the judge brief:
- Concrete buy + amount + moment: $92 work boots, bought for a named
  person, for a named reason -- not a vague intention like "save it" or
  "invest it".
- Plain words, one read: no jargon, no in-joke, every word doing work.
- The honest detail that sticks: "his soles flap when it rains" is a
  small, seen thing, and "too proud to ask" is the confession -- the
  purchase is really about pride, not footwear.
- Short on purpose: 118 characters, so the size tie-break stays small.

Sparring (three candidates, judged against the brief):
- A (135 chars): steak dinner for dad, "he spent twenty years skipping
  his own birthdays so I could have mine" -- strong turn, but the
  birthday-sacrifice image is a familiar trope and it runs 17 chars
  longer than the winner.
- C (141 chars): $97 LEGO set for the kid, build it together past
  bedtime -- warm and concrete, but catalogue-circling is a common
  image and it is the longest of the three.
- B (118 chars, chosen): the shortest, and the only one whose honest
  detail is a seen thing ("soles flap when it rains") rather than a
  sentiment; "too proud to ask" lands the confession in the last
  four words.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "My last $100 buys my brother a $92 pair of work boots, because "
    "his soles flap when it rains and he's too proud to ask."
)

MAX_CHARS = 280


def check(line: str) -> None:
    """The gate accepts 1-280 characters of a single line; refuse anything else."""
    if not line.strip():
        sys.exit("entry is empty or whitespace only")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry is {len(line)} chars, over the {MAX_CHARS} gate")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")


def main() -> None:
    check(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts characters and the ranking
    # tie-break counts bytes, so the file holds exactly the line.
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
