#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — one line, at most 120 characters.

The vacuum explains why it missed a spot: it mapped the house 47 times
and its own map still insists the spot does not exist. The line is 116
characters, inside the competition's 120-character cap.
"""

import os

LINE = (
    "I mapped the house 47 times and still missed the spot under the "
    "table \u2014 the one place my map insists does not exist."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
