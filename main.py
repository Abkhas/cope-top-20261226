# SPDX-License-Identifier: MIT
"""One-sentence crypto trader cope: the line five minutes after buying the top.

Candidates drafted and weighed on dry wit, realism, and sharpness:
  1. I didn't buy the top, I bought the last chance before everyone else
     realizes this is cheap.
  2. Perfect entry: if it recovers I'm early, if it doesn't I'm a
     long-term investor now.
  3. The chart needed a local top and, as usual, my buy button volunteered.
  4. Down 18% already, so technically I'm buying the dip from myself.
  5. I wanted exposure, not timing, which is fortunate because apparently
     I only got one.
  6. I'm not exit liquidity; I'm the resistance level future traders will
     respect, assuming I ever see breakeven again.
  7. Good, the shakeout started right after my fill, which proves the
     whales noticed my size.

Winner: candidate 6's exit-liquidity/resistance reversal, grounded with
the concrete five-minute drawdown and the breakeven-exit prayer every
top-buyer actually makes. One sentence, dry, and said to oneself.
"""

import os

LINE = (
    "Down 12% in five minutes: I'm not exit liquidity, I'm the new "
    "resistance level, and I just need price to respect it enough to "
    "let me out at breakeven."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
