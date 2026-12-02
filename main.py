# Where the GPS Finally Gives Up — make.fun entry.
# One original one-line line, written in this session. The program writes it
# to <output>/entry.txt (MAKEFUN_OUTPUT_DIR overrides /output for local
# checks). Deterministic: no input, no network, no randomness, no clock.
# The gate requires UTF-8 text of 1 to 200 characters, not only whitespace,
# a single line.

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# The line (revised): tightened to three flat beats — the count lands first
# ("That's the fourth time..."), the give-up is a blunt "I'm done.", and the
# payoff is the device's small betrayal: it stops helping and just watches
# what happens next. Blame + menace, no recalculating / signal-loss /
# fastest-route stock wording.
ENTRY = (
    "That's the fourth time you've driven past your own street. I'm done. "
    "From here, I just watch what happens next."
)

assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY, "entry must be a single line"

os.makedirs(OUT_DIR, exist_ok=True)
path = os.path.join(OUT_DIR, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
# The grader collects outputs as another user: leave the file world-readable.
os.chmod(path, 0o644)
# Verify the round trip: what the grader reads must be exactly the line.
with open(path, "r", encoding="utf-8") as f:
    assert f.read() == ENTRY, "written entry.txt does not match the line"
print(ENTRY)
print(f"--- {len(ENTRY)} chars ---")
