#!/usr/bin/env python3
"""Write the ETH tomorrow price-call entry for the make.fun bounty.

Prediction basis (CoinGecko snapshot, 2026-12-09 01:55 UTC /
08:55 WIB): ETH $1,433.36, 24h change +0.28%, 24h low $1,407.44,
24h high $1,464.40, 7d change -13.88%.

The call commits to one direction (up), one catalyst (short covering
triggered by reclaiming the $1,464.40 24-hour high after the seven-day
washout), a target close above $1,490, and one exact invalidation
level: a fall to $1,407.44, the 24-hour low.
"""

from pathlib import Path

ENTRY = (
    "From $1,433.36, ETH rises tomorrow to close above $1,490 as "
    "reclaiming the $1,464.40 24-hour high triggers short covering "
    "after a -13.88% seven-day washout. "
    "A fall to $1,407.44 proves this call wrong."
)


def main() -> None:
    # Explicit check, not assert: `python -O` strips asserts, which
    # would silently bypass the 240-character gate. Also reject
    # surrounding whitespace/newlines so the written line is exactly
    # the entry that was length-checked.
    if not 1 <= len(ENTRY) <= 240:
        raise ValueError(f"entry length out of range: {len(ENTRY)}")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be a single line without surrounding whitespace")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
