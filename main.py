"""Pull to Your Chin — v1: a first generic draft.

Writes one line to /output/entry.txt.
"""
import os

LINE = "Butter bread, add cheese, and fry it low and slow until golden and melted."

assert len(LINE) <= 200
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
