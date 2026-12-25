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

Winner, revised after running the first version: candidate 6's
exit-liquidity/resistance reversal, tightened. The first line explained
the breakeven prayer and weakened the punch; the revision states the
exact-top buy instantly and ends on the drier threat — price can respect
the new resistance or find out. One sentence, 126 characters, dry, and
said to oneself five minutes after the fill.
"""

import os

LINE = (
    "Bought the exact top five minutes ago: I'm not exit liquidity, "
    "I'm the new resistance, and price can respect that or find out."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
