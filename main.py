#!/usr/bin/env python3
"""Entry for make.fun "The First $1,000 Playbook".

Writes one short plan, at most 900 characters, for making $1,000
in the first week with an AI agent, to /output/entry.txt.
"""

import os

PLAN = (
    "Day 1: pick one service your agent can deliver in an hour - "
    "product descriptions for small Shopify stores. "
    "Day 2: the agent finds 100 stores with thin descriptions and "
    "emails each owner a personal note with one free rewritten "
    "description attached. Price: $250 for 10 descriptions, paid "
    "upfront by card link. "
    "Days 3-6: follow up once, take 15-minute closing calls. "
    "A 4% close rate on 100 emails is 4 clients: $1,000. "
    "Cost to start: $0 - free agent time, free email, free card link. "
    "The agent does the finding, writing and follow-ups; you do the "
    "closing calls. "
    "First action today: list 20 stores and rewrite one description."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
