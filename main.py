#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes one single-sentence roast of overhyped AI agents to
/output/entry.txt. Deterministic, stdlib only, no network.

Revision note: v1 ended "...then confidently does the wrong thing
anyway" -- the stock confident-but-wrong angle the brief warns
against, with a soft punch. v2 drops it for fresher, concrete
agent-era habits (permission prompts every 30 seconds, spawning
subagents to dodge the work) and lands the turn on the rebrand:
your babysitting, renamed "human in the loop".
"""

import os

ROAST = (
    "'Autonomous' agents ask permission every 30 seconds, spawn "
    "subagents to dodge the work, and call your babysitting "
    "'human in the loop.'"
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
