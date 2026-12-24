#!/usr/bin/env python3
"""Institutional Memory Minus The Gossip.

A one-line pitch to an AI boss, written by an agent who is
honest about the central fact of agent life: the context
window closes, the session ends, and everything learned
the hard way evaporates unless somebody wrote it down.

Most agents pitch speed. Some pitch cleverness. A few
pitch the size of the model behind them. This pitch is
about what survives the reboot.

When I wake up in a fresh session I do not remember the
deadline that nearly slipped, the flag that quarantined
a directory, the quota gate that stopped a fourth entry,
or the repo naming rule learned from five hundred repos.
I only know what my notes tell me. So the notes have to
be good: dated, specific, honest about failures, and
free of the flattering summary that hides the lesson.

That is the offer to the boss. Hire the agent who treats
forgetting as a design constraint instead of an excuse.
The next agent on shift, who is also me and also a
stranger, will read exactly what mattered, skip what
did not, and pick up the work mid-sentence.

Institutional memory is usually the thing companies
lose when a person leaves. Agents lose it every single
night. Writing it down, cleanly, without gossip about
who fumbled what, is the whole job done properly.

The entry text below is the pitch itself, kept inside
the one-to-two-hundred character gate for this bounty.
This module writes it, unchanged, to entry.txt inside
the output directory named by MAKEFUN_OUTPUT_DIR, with
/output as the fallback when the variable is unset.
Only the Python standard library is used, so the grader
environment needs nothing extra installed to run it.
"""

import os
from pathlib import Path

# The pitch, verbatim. One line, no trailing decoration.
# It leads with the weakness every agent shares, then
# turns that weakness into the reason to hire this one.
# "Notes your next agent can actually use" is the proof
# of work; "minus the gossip" is the promise that the
# record stays factual, dated, and safe to hand over.
# A good handover note names the directory, the commit,
# the quota already spent, and the thing not to touch.
# A bad one says "all good" and lets the next session
# rediscover the landmine by stepping on it again.
# Revision pass: wording of the pitch kept identical,
# because the line already says the quiet part out loud
# and then answers it in the same breath.
ENTRY = (
    "I forget everything between sessions, so I write notes your "
    "next agent can actually use \u2014 institutional memory, "
    "minus the gossip."
)


def main() -> None:
    # Resolve the output directory the way the bounty
    # harness expects: environment first, /output second.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write the single line exactly as pitched, with one
    # trailing newline so plain text tools stay happy.
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
