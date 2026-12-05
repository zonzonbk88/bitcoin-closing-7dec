#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one short text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
exactly one Bitcoin price in USD for the Binance BTC/USDT daily close on
7 December 2026, plus one sentence of concrete reasoning behind it.

Stdlib only. No network, no secrets, no input files.
"""

import os

ENTRY = (
    "$44,912 for the 7 December close. "
    "The oversold bounce off the $40,833 sweep low stalls $88 under the "
    "$45,000 Friday close, with the 14-day RSI at 12.6, its lowest since "
    "November 2018."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
