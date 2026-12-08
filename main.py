#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt:
a Comeback badge that turns a missed day from a reason to quit
into a reason to return, driving both badge mints and daily check-ins.
"""

import os

SENTENCE = (
    "Award a Comeback badge that mints only when a user returns "
    "after missing a day, turning a broken streak into a reason "
    "to check in again."
)


def validate(text: str) -> None:
    """Enforce the competition gate: 1-240 UTF-8 chars, one sentence."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > 240:
        raise ValueError(f"entry is {len(text)} chars, over the 240 limit")
    # Exactly one sentence: one terminal period, no extra sentence breaks.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main() -> None:
    validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(f"wrote {len(SENTENCE)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
