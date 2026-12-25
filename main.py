# SPDX-License-Identifier: MIT
"""One-sentence crypto trader cope: the line minutes after buying the top.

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

Revision after duelling: the exit-liquidity/resistance line was replaced
by the packet's final winning line. It takes the oldest cope in trading
-- it is not a loss until you sell -- and lets the buyer rebrand himself
a long-term investor four minutes after buying the exact top. The loss
is denied, the identity is upgraded, and the four-minute holding period
exposes both. Verified by running the entry: /output/entry.txt holds the
exact 91-character sentence, no trailing newline. One sentence, dry, and
said to oneself minutes after the fill.
"""

import os

LINE = (
    "It's not a loss until I sell, so I've been a long-term investor "
    "for about four minutes now."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
