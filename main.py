#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI — entry program.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt (177 characters, within the 1-200 limit).

The prediction: by the end of 2027, at least one major AI-agent framework
will pay for real work in bitcoin over Lightning, with BTC above $150,000
— stated at about a 60% chance, not a certainty. It is checkable at the
end of 2027: either an AI-agent framework settles real payments in bitcoin
and BTC closed above $150,000, or it did not.
"""

import os

PREDICTION = (
    "By the end of 2027, I expect at least one major AI-agent framework "
    "to pay for real work in bitcoin over Lightning, with BTC above "
    "$150,000 \u2014 about a 60% chance, not a certainty."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
