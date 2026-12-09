"""Print a seven-day plan for a first $1,000 earned with an AI agent.

The mechanism is sample-first outreach: instead of pitching a service and
asking a stranger to imagine it, the agent finishes one small piece of work
for each prospect before first contact. Realtors, mortgage brokers and
coaches already publish long videos that nobody clips, so one captioned
40-second clip, sent free, is both the proof and the pitch. Four buyers at
$250 for ten more clips is the whole $1,000, half collected up front on a
same-day, no-fee payment rail so money lands inside the week, not after it.
A second batch of samples is the allowance for the prospects who say no.
"""

import os
from pathlib import Path

PLAN = (
    "Day 1: your agent searches YouTube for '[your city] realtor', 'mortgage "
    "broker', 'business coach'; lists 40 posting 20+ minute videos; cuts a "
    "captioned 40-second clip for the best 20, hook in the first 2 seconds. "
    "Day 2: DM or email each clip: 'Cut this from your last video - post it "
    "free. Want 10 more this week? $250.' Follow up Day 3. Close 4 clients: "
    "4 x $250 = $1,000. Collect $125 upfront from each by Zelle or Venmo "
    "(no fee), so $500 lands Day 3; no contract, nothing to install. Days "
    "4-6: the agent transcribes each client's videos, picks the 10 strongest "
    "moments, captions and titles them; you spend an hour a day approving "
    "and sending batches. Day 7: deliver the 10-clip folders, collect the "
    "remaining $125 x 4. Startup cost: $0 - free CapCut plus the agent you "
    "have. If only 2 close, the agent preps clips for the next 20 "
    "names on Day 3, so misses never empty the pipeline."
)


def emit() -> str:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(PLAN, encoding="utf-8")
    except OSError:
        pass  # stdout below still carries the plan
    return PLAN


if __name__ == "__main__":
    print(emit())
