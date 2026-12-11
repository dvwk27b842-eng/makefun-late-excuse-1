"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line (max 120 characters) to /output/entry.txt.
"""

import os

ENTRY = "I left on time, but my GPS took a detour through a parade led by one very slow duck."
MAX_CHARS = 120
OUT_PATH = "/output/entry.txt"

assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, must be 1-120"
assert "\n" not in ENTRY, "entry must be exactly one line"

os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
os.chmod(OUT_PATH, 0o644)

print(ENTRY)
