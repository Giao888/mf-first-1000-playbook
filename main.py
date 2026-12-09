"""The First $1,000 Playbook: one short plan for making $1,000 in the
first week with an AI agent.

Entry for make.fun's "The First $1,000 Playbook" bounty. The program
writes the plan as one text (at most 900 characters) to
/output/entry.txt (or to the directory named by MAKEFUN_OUTPUT_DIR
when the harness sets it).
"""

import os
import sys

# The plan: one concrete offer, priced and counted day by day, with
# the agent doing the research, drafting and delivery while the human
# approves and closes. Start cost $0 (free tiers only).
PLAN = (
    "Day 1: pick one offer -- $250 'AI inbox triage' for small Shopify "
    "stores. Your agent finds 100 stores, locates the owner's email, and "
    "drafts a short pitch: a 2-day free trial where it reads the inbox, "
    "drafts replies, and flags the 5 that need a human. "
    "Day 2-3: send 50 pitches a day (agent drafts, you approve). A 4% "
    "reply rate gives 4 calls; close 2 at $250 a month = $500. "
    "Day 4-5: run trial 1 with the agent drafting replies while you check "
    "twice a day; collect $250 upfront for month one, then start trial 2 "
    "the same way. "
    "Day 6-7: ask both clients for one referral each and close 2 more at "
    "$250 = $1,000. Expect half the pitches ignored and one trial to "
    "stall -- the referral step covers it. "
    "Start cost: $0, free tiers only. Money lands by card or PayPal the "
    "day each client signs. First action today: list 20 Shopify stores "
    "with a public contact email."
)

MAX_CHARS = 900


def entry_text() -> str:
    """Return the plan, validated against the gate."""
    text = PLAN.strip()
    if not text:
        raise ValueError("plan must not be empty")
    if not text.strip():
        raise ValueError("plan must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"plan is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    # The gate reads the file as UTF-8; fail loudly here if it ever is not.
    text.encode("utf-8")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry_text())
    return 0


if __name__ == "__main__":
    sys.exit(main())
