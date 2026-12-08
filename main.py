#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Candidates considered:
1. "In 2027, the first AI-run fund will manage $1B on-chain, rebalancing
   hourly with no human approving a single trade." Bold and numeric, but
   it is mostly an AI-trading call; crypto is just the venue, and one
   fund is easy to dismiss as a stunt.
2. "By Dec 2027, 1 in 3 new crypto wallets will be opened by an AI agent,
   not a person, to buy compute, data, and other agents' work in
   stablecoins." The compounding is right, but wallet counts are gameable
   with Sybil wallets, so the metric proves little.
3. Agent-to-agent stablecoin micropayments taking a large share of
   sub-$1 transfers. This won: it names the mechanism (agents paying per
   API call for compute and data, which card rails cannot price), a
   measurable threshold, and a deadline, and it is where crypto and AI
   genuinely compound — agents need money that moves at machine speed,
   and stablecoins are the only rail that does. The closing twist makes
   the implication explicit: crypto's heaviest users stop being human.
   Revised after v1: 25% was too safe to be called bold, so the call was
   raised to over 40%, "sign" replaced the passive "will be" (agents
   holding keys is the real shift), and "per API call" pinned the
   mechanism instead of a generic "paying for compute and data".
"""

import os

LINE = (
    "By December 2027, AI agents will sign over 40% of all stablecoin "
    "transfers under $1, paying each other per API call for compute and "
    "data — crypto's biggest users won't be human."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
