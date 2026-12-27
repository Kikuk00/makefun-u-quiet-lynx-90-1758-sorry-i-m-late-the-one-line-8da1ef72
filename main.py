"""Sorry I'm Late: one funny, lightly plausible excuse in <=160 characters."""

import os

LINE = (
    "Sorry I'm late — I left your message open as a reminder until "
    "it became furniture, and I don't usually talk to furniture."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
