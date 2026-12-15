"""Funniest 3 AM Trading Bot Status Line.

Writes a single 3 AM trading-bot status line (139 characters, under
the 140-character limit) to /output/entry.txt.

Deterministic: the same bytes on every run. No network, no input
files, no environment secrets, no dependencies beyond the standard
library. Exits 0 after writing the entry.
"""

import os

LINE = " ".join(
    [
        "03:41 - good news: I found SOL's bottom.",
        "Bad news: I found it by selling there, then buying back",
        "40% higher out of respect for its journey.",
    ]
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
