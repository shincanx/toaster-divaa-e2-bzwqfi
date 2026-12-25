#!/usr/bin/env python3
"""Dial Stuck on Volcano - a toaster excuse in one petty breath.

Craft notes for this second entry, written from the countertop up:
The voice has to belong to one particular appliance, not to any
kitchen gadget that could swap places with a kettle and keep the
same joke. So the grievance is stacked in the order a toaster would
actually keep its ledger: first the mornings, because repetition is
what turns a chore into a grudge; then the crumbs, because nobody
ever empties the tray until the smoke makes it a household meeting;
then the missing cleaning, which is the owner's real confession
hiding inside the toaster's excuse; and finally the dial, because a
setting with a nickname lets the machine blame both the hand that
turned it and the hand that never turned it back.

The number matters. Four hundred mornings sounds counted, the way
a resentful appliance would count, tallying every pale slice that
went in hopeful and every dark one that came out as evidence. A
round vague span like years would feel borrowed; a specific count
feels kept in a little scorched notebook behind the lever.

The punchline sits in the back half on purpose. The front half is
the bill of complaints, itemised and deadpan, so the reader leans
in expecting a plea. Instead the toaster delivers a verdict: the
burnt ending was rehearsed by the owner, practised morning after
morning, until the machine merely performed the final scene. That
reversal keeps it an excuse rather than an apology, which is the
whole comic engine here - guilt with its chin up.

No title inside the entry, no quotation marks wrapping the line,
no explanation trailing after it. One line, first person, under
the character gate, with the grudge doing all the explaining.
The program itself stays deliberately plain: standard library
only, one string, one file written exactly where the grader
expects it, and a local fallback so a human can run it anywhere
and read precisely what will be judged, byte for byte.
"""

import os

# Final revision after the first local run: the commas now tick
# off each neglect like items on a receipt, the quoted nickname
# for the highest setting makes the dial feel personally named
# by this household, and "finally" lets four hundred mornings of
# patience snap in a single word before the rehearsed ending.
# The line stays one breath, first person, and well under the
# gate, so the excuse reads as a verdict rather than a summary.
ENTRY = (
    "After 400 mornings of crumbs, no cleaning, and a dial stuck "
    "on 'volcano,' I finally gave your toast the ending you rehearsed."
)


def output_path():
    """Return where entry.txt belongs for this run.

    The grader sets MAKEFUN_OUTPUT_DIR; a local run without it
    writes beside the working directory so the result is easy
    to inspect without hunting through temporary folders.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    return os.path.join(directory, "entry.txt")


def main():
    """Write the single-line excuse plus its trailing newline."""
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
