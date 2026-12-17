#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — Prove It.

Entry for the make.fun bounty of the same name. Writes one funny
one-line text a grandma would send, at most 120 characters, to
/output/entry.txt.

Five drafts were scored against the published judge brief (it is a
grandma text first, the joke lands, her voice and gentle mischief,
works in one read, fresh rather than stock) and the winning-style
guide (first person, a named scene, a number, a twist last):
(1) the doctor at 84, beaten at cards, parking spot taken — kept:
    one clear scene, her age is the setup and the spot is the twist;
(2) telling Grandpa the Wi-Fi password wrong in her sleep — warm,
    but the mischief needs a second read to land;
(3) hearing aids in the fridge, smiling and nodding — relatable,
    closer to a stock grandma joke;
(4) yelling BINGO for a sneeze, Marge unforgiving since 2019 —
    specific, but bingo is the most crowded grandma setting;
(5) the casserole at 350, and so am I — a neat pun, but "so am I"
    is ambiguous on a single read, and the brief rewards clarity.
Draft 1 was kept unchanged after scoring highest on one-read
clarity, freshness and the last-clause twist.

Run locally: python3 main.py
"""
import os
import sys

MAX_CHARS = 120

ENTRY = (
    "I told the doctor I'm 84 and still sharp; he said 'prove it,' "
    "so I beat him at cards and took his parking spot."
)


def output_path():
    """Return /output/entry.txt in the grader, ./output locally."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def check(text):
    """Enforce the sealed gate: UTF-8 text of 1..120 characters."""
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    for needle in ("84", "doctor", "cards", "parking spot"):
        if needle not in text:
            raise ValueError(f"missing concrete detail: {needle}")
    return text


def main():
    text = check(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
