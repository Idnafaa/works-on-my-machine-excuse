# It Works on My Machine: One Line Excuse

The excuse, right after "it works on my machine" when it fails everywhere else:

> it works on my machine — but only because my .env still holds the staging API key from March, and prod rotated its key at 02:14 while the CTO was screensharing the deploy

`main.py` validates the line (one line, 1–200 UTF-8 chars) and writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (fallback `OUTPUT_DIR`, then `/output`).

Bounty: https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016

---

Built with https://make.fun/r/01tnmm85
