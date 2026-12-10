#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps (Akun 1 / @joyboy1).

Writes one sentence answering whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, to /output/entry.txt.

Thesis: agents win, because they close the loop on real user complaints
overnight, while human teams are still debating the roadmap in Monday's
meeting. One sentence, no hedging, no jargon.
"""

import os

SENTENCE = (
    "Agents will ship better everyday apps by the end of 2027, because "
    "they iterate on real user complaints overnight while humans are "
    "still debating the roadmap in Monday's meeting."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
