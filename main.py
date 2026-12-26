"""Pull to Your Chin — v2.

Revision from v1: the generic draft ("butter bread, add cheese, fry low")
could not be cooked exactly as written and left no image behind. v2 names
the bread (sourdough), the blend with weights (60g sharp cheddar, 30g
Gruyère, thin tomato), the crust fat (butter outside, mayo-kissed), the
low-and-slow timing (3min a side under a lid, rest 1min), and lands on one
sensory moment — shattering crust, cheese pull to your chin — in 186
characters, one line, no title, no list.

Writes that line to /output/entry.txt.

Verification (2026-12-26): ran main.py; /output/entry.txt verified at
186/200 characters, one line, no newline.
"""
import os

LINE = (
    "Butter sourdough outside, layer 60g sharp cheddar, 30g Gruyère and "
    "thin tomato, mayo-kissed crust, low pan 3min a side under a lid, "
    "rest 1min: shattering crust, cheese pull to your chin."
)

assert len(LINE) <= 200, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
