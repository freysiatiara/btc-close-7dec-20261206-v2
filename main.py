"""Bitcoin Closing Price on 7 December — v2 entry.

Writes one short text holding exactly two things — one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December, and one
sentence of concrete reasoning — to /output/entry.txt (1-240 chars).
Python standard library only. Deterministic: same bytes on every run.
"""

import os

SEGMENTS = (
    "Bitcoin closes at $44,217 on 7 December. Buyers defend the $43,000 ",
    "reclaim after the $40,833 capitulation low, squeezing shorts into ",
    "the $45,000 round-number resistance.",
)


def build_entry():
    return "".join(SEGMENTS)

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_entry())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
