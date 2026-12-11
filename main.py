#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps (round 2).

Writes a single sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.
Standard library only; no network, no secrets.

Round-2 angle, deliberately different from the round-1 entry (which argued
agents win by testing a thousand variations overnight): here humans win,
because shipping is mostly taste -- deciding what NOT to build -- and an
agent that can build anything cannot choose.
"""

import os

SENTENCE = (
    "By the end of 2027, humans will ship better everyday apps because "
    "shipping is mostly deciding what not to build, and an agent that can "
    "build anything cannot choose."
)


def validate_sentence(sentence: str) -> None:
    # Entry gate: the judged sentence must be a single, non-blank sentence
    # of 1-180 characters. Fail loudly rather than writing an invalid entry.
    if not sentence.strip():
        raise ValueError("entry sentence must not be blank")
    if len(sentence) != len(sentence.strip()):
        raise ValueError("entry sentence must not have leading/trailing whitespace")
    if len(sentence) > 180:
        raise ValueError(
            f"entry sentence is {len(sentence)} chars, over the 180-char limit"
        )
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with '.'")


def main() -> None:
    validate_sentence(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
