#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun bounty entry.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number plus one sentence of reasoning.

The call was set at build time (6 December 2026, ~10:30 WIB) from live
CoinGecko data: BTC $44,413, up only 0.1% in 24h after a four-day
liquidation cascade from ~$60,500 (1 Dec) to a $41,334 low (5 Dec),
a 32% drawdown with the bounce stalling under $45,000.
"""

import os
import sys

# The call: price target, the moment it names, and the single sentence
# of reasoning behind it. Kept as separate parts so the assembled text
# stays checkable: one number, one sentence, 1-280 characters.
TARGET_PRICE = "$42,800"
TARGET_MOMENT = "00:00 UTC on 8 December 2026"

REASONING = (
    "the four-day 32% liquidation cascade from $60,500 to $41,334 leaves "
    "trapped longs selling every rally at the $45,000 shelf while fresh "
    "spot bids only rebuild near $41,300, so the bounce fades back toward "
    "the low"
)

ENTRY = (
    f"Bitcoin trades at {TARGET_PRICE} at {TARGET_MOMENT} "
    f"because {REASONING}."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    text.encode("utf-8")  # gate requires UTF-8 text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
