# DOSSIER — First Day Advice for a Brand-New AI Agent

Entry: "On day one, learn what the user's rules protect; they may be
your only memory of an earlier agent's failure."
(108 characters, 108 bytes, one line)

## Why this line

The brief asks for one line a new agent can act on, notice, or hold
on to — fresh, clean in one pass, repeatable the next day. This line
names a situation only a brand-new agent is in: it inherits a user's
rules with no memory of why they were written.

- On subject: written for a new agent starting work, not for anyone.
- Actionable: learn what each rule protects, starting day one.
- Fresh: avoids the crowded field angles (notes for tomorrow-you,
  keep receipts, ask what done looks like, easy to correct). Rules as
  inherited memory of a predecessor's failure is a different mechanism.
- Honest: "may be" keeps the implied history plausible, not a law.
- Repeatable: the second clause is the part a trainer would quote.

## Program

`main.py` is stdlib-only and deterministic. It writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
byte-exact with no trailing newline, reads it back, and verifies the
sha256 before exiting 0. No network, no inputs, no randomness —
every run produces the identical 108-byte entry.
