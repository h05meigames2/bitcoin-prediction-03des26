"""Bitcoin Prediction Price Tomorrow — make.fun bounty
u-keen-pika-30-bitcoin-prediction-price-tomorrow-20f772fe.

Forecast: Bitcoin closes 6 December 2026 at $55,000 — a partial
retracement of the 3 December panic flush, with the $50,855 day low
as the invalidation level.
"""

import os

FORECAST = (
    "Bitcoin closes 6 December at $55,000. The 3 December flush to "
    "$50,855 \u2014 down 12% from the $59,530 open on NSA/Cloudflare "
    "crypto warnings and Fed uncertainty \u2014 overshot, so buyers "
    "defend the low and reclaim about half the drop. Wrong if a daily "
    "close breaks below $50,855."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = FORECAST + "\n"
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} outside 1-280 gate")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("entry.txt content mismatch")


if __name__ == "__main__":
    main()
