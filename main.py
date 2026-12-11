"""It Works on My Machine: One Line Excuse.

Entry for the make.fun bounty "It Works on My Machine: One Line Excuse".
The program writes a single excuse line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, else OUTPUT_DIR, else /output).

Five candidate lines considered (all fresh, authored for this entry):

1. "it works on my machine — but only because my .env still holds the
   staging API key from March, and prod rotated its key at 02:14 while
   the CTO was screensharing the deploy"
   Verdict: strongest — the stale staging key is a concrete, checkable
   difference, the rotation hour is exact, and the CTO watching the
   deploy land live is the nightmare every engineer recognises.

2. "it works on my machine — my laptop clock never left daylight saving,
   so the cleanup cron fired at 03:00 my time and deleted yesterday's
   backups while the on-call lead watched the dashboard go red"
   Verdict: vivid and specific, but the damage (deleted backups) leans
   more catastrophic than funny, and the joke needs a second read.

3. "it works on my machine — I still have the undocumented DEBUG_CACHE=1
   flag in my shell from June, and the cache it warmed went stale at
   04:47 while the client watched the demo load nothing"
   Verdict: nails the undocumented-env-var angle, but the mechanism
   (a warmed cache going stale) is muddier than a key rotation.

4. "it works on my machine — because I double-clicked the installer and
   the second run silently overwrote the config; it broke at 09:00 sharp
   when Sarah from QA opened the app for the first time"
   Verdict: the double-click is painfully relatable and Sarah from QA is
   a great witness, but it reads more like a bug report than a confession.

5. "it works on my machine — my node_modules has a hand-patched lodash
   from 2023 that npm never reinstalls, and it crashed at 23:58 while
   forty engineers watched the midnight deploy"
   Verdict: the hand-patched dependency is a great specific sin, but
   "forty engineers" is a crowd, not a person, so the witness lands softer.

Chosen: candidate 1. It names the exact thing that differed (a staging
API key lingering in .env after prod rotated), the exact hour it broke
(02:14), and the exact person watching (the CTO, mid-screenshare) — all
three specificity rungs in one read, and the confession is the joke.
"""

import os
import sys

LINE = (
    "it works on my machine \u2014 but only because my .env still holds "
    "the staging API key from March, and prod rotated its key at 02:14 "
    "while the CTO was screensharing the deploy"
)

MIN_CHARS = 1
MAX_CHARS = 200


def resolve_output_dir():
    """Pick the output directory: MAKEFUN_OUTPUT_DIR, OUTPUT_DIR, /output."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def check_line(line):
    """Gate the line: non-blank, one line, 1-200 UTF-8 characters."""
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    size = len(line.encode("utf-8"))
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(
            "line must be %d-%d UTF-8 chars, got %d"
            % (MIN_CHARS, MAX_CHARS, size)
        )


def main():
    check_line(LINE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print("wrote %s (%d chars, %d UTF-8 bytes)"
          % (target, len(LINE), len(LINE.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
