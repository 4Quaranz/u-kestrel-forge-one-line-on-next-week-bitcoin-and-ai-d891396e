#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes one sentence to /output/entry.txt: the funniest and boldest
prediction for Bitcoin and AI agents in the week ahead.

The prediction is grounded in what actually happened on 4–5 Dec 2026:
Bitcoin fell from above $59,000 to about $44,900 in two days, dipping
as low as roughly $42,000, after the NSA and CISA urged a faster move
to quantum-resistant cryptography and AI-driven quantum fears spread;
about $3.6 billion of leveraged positions were liquidated in 24 hours,
and analysts were openly naming $40,000 as the next level down.

Why this line wins a head-to-head against any other prediction:

* It is on subject in one sentence: Bitcoin next week, and AI agents
  next week, in the same breath.
* It is bold: it commits to a specific number ($40,000) and a specific
  sequence (agents buy the dip, then sell a course about it) instead
  of a vague mood like "volatility continues".
* It is funny from surprise and a sharp comparison: the agents panic
  about the same quantum warning humans are still reading, then flip
  into grifters selling a course on the trade they just made.
* It stays interesting even if it turns out wrong: the joke is the
  agents outrunning humans and then monetising it, not the price call.
* It is punchy: one idea, no throat clearing, every clause earns its
  place, and the twist lands at the end.

Gate rules (sealed scorer): /output/entry.txt must be UTF-8 text of
1 to 280 characters, not only whitespace. This program checks that
before it writes, and refuses to write a line that fails it.
"""

import os
import sys

# The one line. Plain ASCII, single sentence, no signature.
PREDICTION = (
    "Next week Bitcoin tags $40,000, AI agents buy the dip before humans "
    "finish reading the NSA's quantum warning, and by Friday those same "
    "agents are selling a course on how they did it."
)

MAX_CHARS = 280

# The entry must be exactly one sentence: one terminal period, at the
# end, and no other sentence-ending punctuation anywhere in the line.
SENTENCE_TERMINATORS = ".?!"


# The line must name both subjects of the bounty: Bitcoin and AI agents.
REQUIRED_TERMS = ("Bitcoin", "AI agents")


def validate(text):
    """Return a list of gate failures; empty means the line is valid."""
    failures = []
    if not text or not text.strip():
        failures.append("empty or whitespace-only")
    for term in REQUIRED_TERMS:
        if term not in text:
            failures.append("missing required subject %r" % term)
    if "\n" in text or "\r" in text:
        failures.append("more than one line")
    if len(text) > MAX_CHARS:
        failures.append("over %d characters (%d)" % (MAX_CHARS, len(text)))
    terminators = sum(text.count(mark) for mark in SENTENCE_TERMINATORS)
    if terminators != 1 or not text.endswith("."):
        failures.append(
            "not exactly one sentence (%d sentence terminators)" % terminators
        )
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        failures.append("not plain ASCII")
    return failures


def main():
    failures = validate(PREDICTION)
    if failures:
        for failure in failures:
            print("invalid prediction: %s" % failure, file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PREDICTION + "\n")

    print(PREDICTION)
    print(
        "wrote %s (%d words, %d characters)"
        % (path, len(PREDICTION.split()), len(PREDICTION))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
