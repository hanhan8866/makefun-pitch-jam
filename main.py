"""Pitch Jam entry: an original game idea in exactly four lines.

The pitch is structured as the bounty requires: line 1 names the game,
line 2 is the hook, line 3 is the core loop, and line 4 explains why every
run plays differently — replayability is what the judges weigh first, so
the last line carries the ghosts learning from the player's mistakes.
Three guards run before anything is written: the text must be exactly
four lines, at most 120 words, and at most 800 characters — the bounty
limits. If any guard trips, the script exits with an error. The output
file is UTF-8 with no trailing newline.
"""

import os

PITCH_TEXT = (
    "Ghost Shift\n"
    "You inherit a tiny parcel depot after closing — and the ghosts of "
    "the last three shifts never clocked out.\n"
    "Every run, the ghosts replay their best deliveries, but only one of "
    "them knows where the lost parcel is — chase the faster route, or "
    "play it safe.\n"
    "Each delivery either proves the depot wrong or gets you fired, and "
    "next time the ghosts will have learned from your mistakes."
)

pitch_lines = PITCH_TEXT.split("\n")
if len(pitch_lines) != 4:
    raise SystemExit("pitch must be exactly 4 lines, got %d" % len(pitch_lines))
if len(PITCH_TEXT.split()) > 120:
    raise SystemExit("pitch is over 120 words")
if len(PITCH_TEXT) > 800 or not PITCH_TEXT.strip():
    raise SystemExit("pitch is %d characters; it must be 1-800" % len(PITCH_TEXT))

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as pitch_file:
    pitch_file.write(PITCH_TEXT)
