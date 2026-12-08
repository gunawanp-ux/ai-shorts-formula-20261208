#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention — make.fun entry.

Writes the Shorts formula to entry.txt. The grader runs this program
with MAKEFUN_OUTPUT_DIR set to the output mount (or /output by
default); the formula is written with no trailing newline so the gate
counts exactly the formula's characters.
"""

import os

FORMULA = (
    "HOOK 0-2s: alarm shot, 'My wallet earned while I slept.' "
    "CAPTIONS: word-by-word bold white, $ green. BEATS: 0-6 "
    "alarm+balance, 6-14 agent 02:00/03:30/05:00, 14-22 the failure, "
    "22-30 balance now + 'tomorrow: crash test?' TOOLS: ChatGPT, "
    "ElevenLabs, CapCut captions, 9:16."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
