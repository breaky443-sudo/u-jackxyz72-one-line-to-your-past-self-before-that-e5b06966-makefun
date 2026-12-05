"""One line to my past self before that trade.

Writes the entry to /output/entry.txt (created if needed).
The line must be exactly one line, 1-280 UTF-8 characters.
"""

import os

LINE = (
    "Hey, past me \u2014 don't open that 20x SOL long at $212 at 2 a.m.: it "
    "wicks to $178 by breakfast, liquidates your whole account, and the dip "
    "you're buying has another 40% to fall."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
