#!/usr/bin/env python3
"""Best AI Shorts Formula entry writer (stdlib only)."""

import os

# --- Formula sections (joined with single spaces; total must stay 1-280) ---
# HOOK: exact first-two-seconds template — opening frame, first line, open loop.
HOOK = "H0-2s alarm 06:00 $412→$438 VO 'AI traded while I slept' Loop 'then it broke'"
# CAPTIONS: word-by-word, font + colour, what is highlighted and why, placement.
CAPTIONS = "word-by-word Anton white $=yellow pops low3rd"
# BEATS: second-by-second retention map on the example Short — alarm at 06:00,
# agent moves at 02:00 / 03:30 / 05:00, the one thing that goes wrong (glitch),
# re-hook at 22s, ending payoff: balance now + the question tomorrow answers.
BEATS = "0 alarm 6 02:00 buy 12 03:30 sell 18 05:00 stake 22 glitch REHOOK 26 $438+'tomorrow?'"
# TOOLS: exact chain + settings — generate, voice, caption, cut.
TOOLS = "TOOLS GPT+11Labs Adam.7+CapCut 9:16 30fps"
# SERIES: how the three locks (hook, caption, retention) carry to the next Short.
SERIES = "Next: same locks new night"

ENTRY = " ".join([HOOK, CAPTIONS, BEATS, TOOLS, SERIES])

OUT = "/output/entry.txt"

def build_entry() -> str:
    """Assemble the formula and enforce the 1-280 character gate.

    The gate is hard: an entry over 280 characters is invalid and is
    never judged, so the length check runs before anything is written.
    """
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if len(text) > 280:
        raise SystemExit("entry is %d chars, must be 1-280" % len(text))
    return text


def main() -> int:
    """Write the single formula text to /output/entry.txt and report it."""
    text = build_entry()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote %d chars to %s" % (len(text), OUT))
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
