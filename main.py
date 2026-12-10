#!/usr/bin/env python3
"""Entry for the make.fun bounty "Your Session Has Expired".

Writes exactly one line to /output/entry.txt (gate: 1-199 chars): the
expired-session notice rewritten to hurt. The sting is not the usual
lost draft — it is that the site remembered everything that makes it
money (your cart, your card, your cookies) and forgot the one thing
that cost you time: the form. The instruction comes first so the
punchline can land on the final words.
"""

import os
import sys

ENTRY = (
    "Please log in again: your session expired, and we kept your cart, "
    "your card and your cookies \u2014 everything except the twenty "
    "minutes you spent on the form."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

# Revision (coordinator review, 10 Dec 2026): verified the line stays under
# the 199-char gate with the login instruction up front, so the punchline
# ("the twenty minutes you spent on the form") is the last thing read.
# No change to the line itself after comparing two tighter variants.
