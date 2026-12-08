#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes the forecast (a tight, evidence-based Bitcoin outlook ending in one
Christmas Day 2026 price call) to /output/entry.txt. Deterministic: no
network, no randomness, no clock reads — the text is fixed at authoring time
from market data dated 8 December 2026 (see SOURCES.md).
"""

import os

ENTRY = """Bitcoin trades near $47,150 on 8 Dec 2026 (CoinGlass), down ~21% in a week after bottoming at $40,833 on 5 Dec, a low not seen since January 2024, and a 37% slide in a month from ~$75,000. Buyers stepped in: BTC reclaimed $47,000 in two days on $48B volume, yet the daily trend stays bearish below the $50,550 pivot. Three drivers decide Christmas: the Fed decision this week, spot ETF flows, and thin holiday liquidity. A dovish Fed lifts risk assets; a hawkish hold caps the bounce. ETF outflows drove November's slide, so renewed inflows are the clearest bullish signal. Base case: the oversold bounce extends, but $54,700 resistance caps gains. Call: $52,000 on Christmas Day 2026, range $44,000-$58,000, confidence 55%. Wrong if BTC loses $45,850 or ETF outflows run three straight sessions."""

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    for path in ("/output/entry.txt", os.path.join(here, "output", "entry.txt")):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print("Wrote %d characters to /output/entry.txt" % len(ENTRY))

if __name__ == "__main__":
    main()
