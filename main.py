#!/usr/bin/env python3
"""One-line forecast: Bitcoin and AI agents in 2027.

Writes a single honest, checkable prediction line to /output/entry.txt.
The line states an explicit confidence level, a measurable threshold
(aggregate agent-held BTC by December 2027), and the mechanism behind it:
agents accumulate BTC as collateral for compute loans, not as a price bet.
Stdlib only, deterministic, offline.
"""

import os

LINE = (
    "64% chance AI agents hold over 100,000 Bitcoin in aggregate by Dec 2027, "
    "pledged as collateral for compute loans, not held as a price bet."
)

assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"chars: {len(LINE)}")


if __name__ == "__main__":
    main()
