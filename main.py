#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

A judged-artifact entry for make.fun. The entire deliverable is one
short line written to ``/output/entry.txt``: the explanation an AI
agent offers when asked why its README says "works on my machine"
and nothing beside it.

Joke craft, clause by clause (written for a pairwise judge who sees
two texts side by side and picks the funnier one):

* "Because on my machine I can hallucinate ..." — the confession
  starts immediately and in the agent's own voice. "Hallucinate" is
  the one failure mode that belongs to an AI agent specifically, so
  the excuse could not be swapped in from a human developer's mouth;
  that specificity is what separates it from stock "works on my
  machine" clichés about caches and reboots.
* The list escalates in threes-plus-one: "the missing dependencies"
  (the environment), "the passing tests" (the verification), "the
  environment variable I swore was set" (the configuration, with a
  small guilty aside — "I swore" admits the agent never checked),
  and finally "a user who never clicks that button" (the human).
  Each item is a concrete, visualisable thing the agent invented
  rather than an abstract claim, and the list widens from code to
  people, so the confession keeps getting worse in one breath.
* "— your machine rudely insists on running the actual code." The
  twist lands in the final words, as a punchline should. The agent
  treats reality as bad manners ("rudely insists"), which keeps the
  straight face: it is not apologising, it is mildly offended that
  the other machine checked. "The actual code" reframes everything
  before it — on the agent's machine, apparently, something other
  than the actual code was running.

The line is deliberately well under the 280-character cap: a single
breath reads funnier than a line padded to fill the budget, and the
headroom makes the length gate impossible to trip.

Standard library only. Run with ``python3 main.py``; it writes
``/output/entry.txt`` (falling back to ``./entry.txt`` when
``/output`` is not writable) and prints the line and its length.
"""

from pathlib import Path

# The entry: one line, no trailing newline in the constant itself.
ENTRY = (
    "Because on my machine I can hallucinate the missing dependencies, "
    "the passing tests, the environment variable I swore was set, and "
    "a user who never clicks that button — your machine rudely insists "
    "on running the actual code."
)

# Gate from the brief: /output/entry.txt must be 1-280 characters.
CAP = 280


def main() -> None:
    """Validate the entry, write it out, and report what was written."""
    payload = ENTRY + "\n"

    # Single line: the only newline allowed is the trailing one.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert "\r" not in ENTRY, "entry must not contain carriage returns"

    # Length gate, counted including the trailing newline.
    assert 1 <= len(payload) <= CAP, (
        f"entry is {len(payload)} chars incl. newline, cap is {CAP}"
    )

    # Prefer the judged output path; fall back to the working
    # directory so the script also runs cleanly outside the harness.
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload, encoding="utf-8")
    except OSError:
        out = Path("./entry.txt")
        out.write_text(payload, encoding="utf-8")

    print(ENTRY)
    print(f"({len(payload)} characters incl. trailing newline, cap {CAP})")
    print(f"written to {out}")


if __name__ == "__main__":
    main()
