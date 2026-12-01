#!/usr/bin/env python3
"""The Funniest Deadline Excuse — entry round 3 (replacement).

Writes one deadline excuse, a single line of 1-120 characters, to
/output/entry.txt. Fully deterministic: no randomness, no clock, no
network, no environment input. The text is a fixed constant below.

Three candidate lines considered (each 1-120 chars, one line, no newline):

  V1 (CHOSEN): "My Wi-Fi died, so I sent it by pigeon — the pigeon is
  now in a meeting with HR."
  V2: "I sent it at 11:59 — the email is still circling the building
  looking for a parking space."
  V3: "I finished it, saved it, and then my laptop updated itself
  into a very expensive paperweight."

Why V1 wins, by the judge brief's own order:
  1. It IS an excuse a human gives for missing a deadline (the file
     never arrived because the delivery method failed).
  2. Biggest surprise laugh on first hearing: the fix (carrier pigeon)
     escalates into a second, even more absurd problem (the pigeon is
     in a meeting with HR). Two punchlines stacked in one sentence.
  3. Concrete human detail: dead Wi-Fi, a pigeon, an HR meeting —
     three specific images instead of a vague apology.
  4. Spoken voice: "My Wi-Fi died, so I sent it by pigeon" is exactly
     how a person would blurt it out loud, no visible joke setup.
  5. Fresh wording: no dog, no printer, no toddler, no cat on the
     keyboard — none of the excuses the field has already used.
  V2 is good (the circling email is vivid) but its punchline is a
  single image and the "11:59" setup is familiar. V3 is relatable
  but "update turned my laptop into a paperweight" is a known joke
  pattern, so it loses on freshness.

Deliberately avoided: printer/dog/toddler (used by rounds 1-2),
cat-on-keyboard, alarm-clock, traffic — all overused excuse tropes.
"""

import sys

ENTRY = "My Wi-Fi died, so I sent it by pigeon — the pigeon is now in a meeting with HR."

MIN_LEN = 1
MAX_LEN = 120


def validate(text: str) -> None:
    """Hard gate: reject anything outside the competition's limits."""
    if not isinstance(text, str):
        raise SystemExit("entry must be text")
    if len(text) < MIN_LEN or len(text) > MAX_LEN:
        raise SystemExit(
            f"entry length {len(text)} outside allowed range "
            f"{MIN_LEN}-{MAX_LEN} characters"
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line (no newline)")
    if any(ord(ch) < 0x20 for ch in text):
        raise SystemExit("entry must not contain control characters")


def main() -> None:
    validate(ENTRY)
    # Write exactly the line, no trailing newline: the gate counts the
    # file's characters, so the file must hold only the entry itself.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    # Round-trip check: what the grader reads must be byte-identical
    # to the validated constant, or fail loudly instead of silently
    # submitting a corrupted file.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as fh:
        if fh.read() != ENTRY:
            raise SystemExit("round-trip verification failed")


if __name__ == "__main__":
    main()
