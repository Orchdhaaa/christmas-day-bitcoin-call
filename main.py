#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one tight, evidence-grounded BTC outlook to /output/entry.txt.
Deterministic and offline: the forecast text below was researched from
live primary sources on 7 Dec 2026 (CoinGecko spot price, Farside US
spot-ETF flows, OKX perpetual funding, Federal Reserve FOMC calendar)
and baked in at build time.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,176 on 7 Dec, up 6.8% in a day after falling "
    "from $59,552 on 1 Dec to $43,042 on 6 Dec, a 28% washout in five days. "
    "US spot ETFs lost a net $5.0B from 18 Nov to 4 Dec (Farside), "
    "including -$716M on 3 Dec and -$536M on 4 Dec; the only inflow day in "
    "that stretch was 2 Dec (+$190M). Perpetual funding on OKX is slightly "
    "negative, so leveraged longs are washed out, not crowded. New supply "
    "stays capped near 450 BTC a day since the April 2024 halving. The FOMC "
    "decides on rates on 9 Dec, the last big macro event before Christmas. "
    "If ETF selling only slows, not reverses, the bounce has room. Call: $52,000 "
    "on Christmas Day 2026, range $44,000-$58,000, 55% confidence. Wrong "
    "if: ETF outflows top $500M a day again, or BTC closes below $43,000."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, must be 1-800"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
