"""Moon's Review of Earth entry: one line, written to /output/entry.txt."""

import os
import sys

LINE = (
    "Four billion years of tides, and Earth still calls my phases mood "
    "swings: five stars for the oceans, one for the tenants."
)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
