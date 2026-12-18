#!/usr/bin/env python3
"""A Rescue, Not a Snack -- round-2 entry for make.fun's
"Last Cookie Excuse: A One-Line Comedy Bout".

The brief: one funny line of at most 120 characters, an excuse for
eating the last Christmas cookie. Excuse first, then funny on the
first read, original, short and well timed, family-friendly plain
English, no brands or links.

Three original candidates were drafted in this session:

1. "The last cookie slipped toward the dog at 11:47 p.m., so I caught
   it with my mouth -- a rescue, not a snack."  (chosen, with the
   dash set as an em dash in the final line)
   A hero/rescue alibi told with total sincerity. The excuse is the
   whole line: a cookie in motion, a dog as the threat, a precise
   time for deadpan credibility, then the visual twist of catching
   it with a mouth, and the last five words deliver the verdict.
   Specific beats adjectives, and nothing in it is a stock Santa,
   reindeer, or crumbs-on-the-shirt gag.

2. "I ate it, but the only witness is the cat, and she's accepted
   three prawns to keep this between us."  (rejected)
   The bribed-witness mechanism is concrete and the prawns are a
   nice Christmas-table detail, but it confesses first and excuses
   second, and the silenced-witness trope is a familiar one. It
   also never says why the cookie had to be eaten.

3. "I ate it at 12:01 a.m. on Boxing Day; by house rules, Christmas
   food left overnight becomes finders-keepers."  (rejected)
   The calendar technicality is tidy and the time is specific, but
   "finders-keepers" is a playground stock phrase, the laugh is
   legalistic rather than visual, and it needs the reader to do
   the Boxing Day arithmetic before it lands.

Round 1's courtroom-evidence angle landed mid-field, so this round
keeps the deadpan, excuse-first register but moves to a fresh scene:
a split-second rescue at the edge of the plate, judged in the final
words. Tightest of the three, and the only one whose punchline is
also its alibi.
"""

import os
from pathlib import Path

# The chosen line: 107 characters, inside the 120-character cap.
LINE = (
    "The last cookie slipped toward the dog at 11:47 p.m., "
    "so I caught it with my mouth \u2014 a rescue, not a snack."
)

MAX_CHARS = 120


def output_dir() -> Path:
    """Where the grader expects entry.txt.

    The harness sets MAKEFUN_OUTPUT_DIR; /output is the documented
    fallback when it does not.
    """
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check(line: str) -> str:
    """Hold the line to the gate: 1-120 UTF-8 characters, one line,
    not only white space, no brands or links."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, cap is {MAX_CHARS}")
    if line.strip() != line or "\n" in line or not line.strip():
        raise ValueError("line must be a single trimmed line of text")
    if "http" in line.lower() or "www." in line.lower():
        raise ValueError("line must not carry a link")
    return line


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is exactly the judged line.
    (target / "entry.txt").write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
