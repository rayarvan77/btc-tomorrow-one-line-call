#!/usr/bin/env python3
"""BTC tomorrow: the sharpest one-line call, for the make.fun bounty.

Writes a single sentence (at most 160 characters) to /output/entry.txt:
an exact BTC/USD closing price for tomorrow (11 December 2026) and
the one macro/on-chain catalyst behind it.

Grounding, checked 10 December 2026 (WIB): BTC traded around
$49,600-$50,400 (CoinMarketCap ~$50,122; Finnhub Binance BTC/USDT
$48,990 at 03:00 UTC), up ~5-6% in 24h after reclaiming $50,000.
US spot Bitcoin ETFs took in a net $418.2M on 8 Dec and $254.9M on
7 Dec -- two straight inflow days totalling ~$632M, the first
back-to-back inflows since 21 Oct, after $5.24B of outflows between
17 Nov and 4 Dec (Farside Investors / TFTC data). The call below bets
the streak runs to a third day and carries the close higher.

Deterministic, standard library only, no network access.
"""

from pathlib import Path

ENTRY = (
    "BTC closes December 11 at $51,250 as a third straight day of spot "
    "ETF inflows \u2014 $632M in two days \u2014 keeps buyers in control "
    "above $50,000."
)

MAX_CHARS = 160


def write_entry(text: str) -> Path:
    """Write *text* to /output/entry.txt, falling back to ./output."""
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    return out


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "$51,250" in text, "entry must name an exact close price"
    assert "ETF inflows" in text, "entry must name its single catalyst"
    assert "\n" not in text, "entry must be a single line"
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
