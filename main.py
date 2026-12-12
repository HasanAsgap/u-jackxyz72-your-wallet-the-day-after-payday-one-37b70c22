#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes the wallet's one honest line to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

LINE = (
    "You had one job \u2014 survive to Friday \u2014 and you spent it on a "
    "standing desk, three subscriptions, and a candle called "
    "Financial Stability."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "the gate allows 1 to 200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
