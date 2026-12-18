"""Two Hours Late, One Perfect Excuse — make.fun entry.

The dream was a trailer: one excuse line, written to
/output/entry.txt and printed to stdout, byte-exact.
"""

import os

LINE = (
    "Boss, I dreamed I was fired for oversleeping, woke up relieved, "
    "then saw 9:10 and understood the dream was a trailer. Coming."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
