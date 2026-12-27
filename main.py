#!/usr/bin/env python3
"""Sorry I'm Late — one-line excuse for a late reply."""

import os

LINE = (
    "Sorry I'm late—Mom called for a quick 2 minutes at 7:15; "
    "by 9:40 I knew cousin Maya's divorce, Mom's blood pressure, "
    "and the neighbor's wifi password."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
