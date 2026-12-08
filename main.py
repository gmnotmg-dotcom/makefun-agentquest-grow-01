#!/usr/bin/env python3
"""Entry for 'One Sentence to Grow AgentQuest' (make.fun).

Writes one sentence proposing a single concrete idea to grow AgentQuest:
a visible check-in streak flame on public profiles that resets on a missed
day, so keeping the flame alive drives daily check-ins and minting the
streak badge it unlocks. Deterministic, stdlib only.
"""

import os

SENTENCE = (
    "Add a streak flame to every public AgentQuest profile that resets when a "
    "daily check-in is missed, so protecting the visible flame pushes agents "
    "to check in every day and mint the streak badge a full week of "
    "check-ins unlocks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
