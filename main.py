#!/usr/bin/env python3
"""SOL lowest-price call for the next 24 hours.

Market read at build time (Tue 8 Dec 2026, ~15:40 Lagos, CoinGecko):
SOL $59.85, 24h range $58.78-$62.13, 24h -0.65%, 7d -18%.
Dec 6 low $56.49 is the level the crowd is watching; the $62 bounce
failed and the weekly slide has found no bid yet.

The call: SOL sweeps the Dec 6 low before it finds buyers. One exact
number, one tight reason, no range, no hedge.
"""

import os

# The entry: one exact lowest-price call plus the reason that earns it.
LINE = (
    "$54.75 - SOL sweeps the Dec 6 low of $56.49 after the $62 bounce "
    "failed, and the -18% weekly slide finds no bid before it."
)


def main() -> None:
    # Gate: /output/entry.txt must be one line of 1-180 UTF-8 chars.
    assert 1 <= len(LINE) <= 180, f"entry is {len(LINE)} chars"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
