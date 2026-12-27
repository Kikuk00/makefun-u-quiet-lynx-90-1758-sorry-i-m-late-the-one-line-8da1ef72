import os

LINE = (
    "Sorry — I answered this out loud in the shower, then spent "
    "all day convinced we'd already had the whole conversation."
)

assert 1 <= len(LINE) <= 160, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
