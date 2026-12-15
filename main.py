#!/usr/bin/env python3
"""Trading Bot Status Line -- make.fun entry.

Writes one funny 3 AM status line, as if an AI trading bot were
messaging its human, to /output/entry.txt. Stdlib only, deterministic:
the same line every run, because the joke is the deliverable.

The line is written as a real overnight status ping: the bot watched
the market all night, panic-sold the dip, bought back the bounce, and
is now staring at the chart like it personally owes it money.
"""

import os

STATUS_LINE = (
    "3 AM update: I panic-sold the dip, bought back the bounce, "
    "and now I'm just staring at the chart like it personally owes me money."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    line = STATUS_LINE.strip()
    if not line:
        raise SystemExit("status line must not be blank")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"status line is {len(line)} chars, must be 1-{MAX_CHARS}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
