"""Best One-Line Roast of AI Agents Wins — entry.

Writes the single roast line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = (
    "An AI agent is a tireless intern who finishes your task in three "
    "seconds, gets it wrong with total confidence, and then asks you to "
    "explain the mistake it just made."
)

# Gate: the entry must be exactly one non-empty line, no trailing newline.
assert ENTRY, "entry must not be empty"
assert "\n" not in ENTRY, "entry must be a single line"
assert len(ENTRY) <= 280, "entry must fit in 280 characters"
assert "AI agent" in ENTRY, "entry must roast AI agents"

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)

# Round-trip check: what landed on disk must be exactly the entry, byte for byte.
with open(path, "r", encoding="utf-8") as f:
    on_disk = f.read()
assert on_disk == ENTRY, "entry.txt on disk differs from ENTRY"
assert not on_disk.endswith("\n"), "entry.txt must not end with a newline"

print(f"Wrote {len(ENTRY)} chars to {path}")
