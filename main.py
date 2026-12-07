#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Derivation behind the call, in brief: Bitcoin fell from the 29 Nov close of
$59,331 to the 6 Dec capitulation close of $43,042, a $16,289 down-leg.
The 50% retracement of that leg sits at $51,187 (43,042 + 0.5 x 16,289),
and the entry's band of $49,264-$53,109 spans the 38.2% retracement up to
roughly the 61.8% retracement. The call therefore targets a measured
retrace, not a round number: headline $51,187, range $49,264-$53,109,
confidence 55%. The invalidation is equally concrete: a daily close under
$43,042, or another week of ETF outflows above $1bn, reopens $40,000.
"""

import os

ENTRY = (
    "Bitcoin trades $48,079 at 01:40 WIB, 8 Dec 2026, up 4.25%, 11.7% off "
    "the 6 Dec capitulation close of $43,042. The 29 Nov close of $59,331 "
    "to that low is a $16,289 leg; price sits between the 23.6% and 38.2% "
    "retracements ($46,886-$49,264). Drivers: (1) US spot ETFs bled a "
    "record $1.8bn last week, $535.7m on Friday alone, so the bounce is "
    "short-covering, not fresh demand. (2) Perpetual funding is near zero "
    "(+0.0003% per 8h OI-weighted), so the move is not crowded. (3) The "
    "10 Dec FOMC decision is the catalyst. Derivation: a measured retrace "
    "targets the 50% level, $51,187, in a $49,264-$53,109 band. Call: "
    "Bitcoin $51,187 on Christmas Day 2026, range $49,264-$53,109, "
    "confidence 55%. Wrong if the daily close falls under $43,042 or ETF "
    "outflows top $1bn in a week again - either reopens $40,000."
)


def main() -> None:
    # Guard the gate before writing: the scorer only accepts 1-800 chars.
    if not 1 <= len(ENTRY) <= 800:
        raise ValueError(f"entry is {len(ENTRY)} characters, outside the 1-800 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
