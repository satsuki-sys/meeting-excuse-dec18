#!/usr/bin/env python3
"""Entry for "The Funniest Excuse for Missing a Meeting" on make.fun.

Writes one sentence (at most 20 words, 1-150 characters) to
/output/entry.txt: the excuse an employee gives their boss after
completely forgetting an important meeting. The joke is the swap --
he did attend a meeting, just somebody else's, and performed so
well that the strangers now depend on him. It is sayable out loud,
with the damage landing in the last three words.
"""

import os

# 17 words, 98 characters: inside the 20-word / 150-character limits.
LINE = (
    "I joined the wrong meeting so convincingly that twelve "
    "strangers are now waiting on my Q3 numbers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
