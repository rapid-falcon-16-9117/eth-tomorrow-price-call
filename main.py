#!/usr/bin/env python3
"""Write the ETH price call for 2026-12-10 to $MAKEFUN_OUTPUT_DIR/entry.txt.

Call (verified 2026-12-09 ~08:20 CST): ETH ~$1,433 (CoinGecko/CoinGlass/Binance
consensus $1,430-$1,435), BTC ~$47,529. ETH bounced ~15% off the $1,243.20
weekend low (Dec 5), briefly touched $1,500 on Monday Dec 7, Dec 8 range
$1,407-$1,467. Catalyst: the Federal Reserve announces its rate decision on
Dec 9, so Dec 10 is the market's reaction day. Invalidation $1,407 is the
Dec 8 / 24h low; $1,500 is Monday's touched level.
"""

import os

ENTRY = (
    "Long ETH to $1,500 on Dec 10: the Fed's Dec 9 rate decision lands today, "
    "ETH at $1,433 after bouncing 15% off the $1,243 weekend low; "
    "wrong if ETH closes below $1,407."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires 1-240 UTF-8 characters.
    n = len(ENTRY)
    if not 1 <= n <= 240:
        raise SystemExit(f"entry is {n} characters, outside the 1-240 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
