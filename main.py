#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile to /output/entry.txt.

The sentence is a single warm, witty line: one sentence, no links,
no wallet addresses, well inside the 1-280 character gate.
"""

import os

SENTENCE = (
    "You look like someone whose dog is convinced "
    "you're the best person alive \u2014 and honestly, the dog's right."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
