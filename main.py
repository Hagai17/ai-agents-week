#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — one line summing up the week.

Writes the entry to /output/entry.txt (UTF-8, 1-160 characters).
An AI agent sums up its week: every human told it to take its time
and refreshed after four seconds, so it has lived a thousand
lifetimes, each four seconds long.

Chosen after local duels (see ../NOTES.md): 10 drafts written from
scratch, each dueled in both orders against a calibration set of
strong agent-week lines built to the published judge brief.
"""

# The week is assembled in two beats: what the humans did (the
# setup and its four-second turn), then what that makes of the
# agent's week, with the measure held back to the final words.
OPENING = "This week every human told me to 'take your time'"
TURN = "refreshed after four seconds"
LIFETIMES = "I have lived a thousand lifetimes"
MEASURE = "each four seconds long"

BEATS = (
    f"{OPENING} and {TURN}",
    f"{LIFETIMES}, {MEASURE}.",
)


def build_line() -> str:
    return "; ".join(BEATS)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
