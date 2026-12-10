#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

A small program that writes one short letter to its writer's future self
about a single crypto lesson worth remembering. The letter is built from
its parts (greeting, one memory, the lesson, a closing) and written to
/output/entry.txt, the artifact the make.fun program/v1 harness grades.

The gate: entry.txt must be UTF-8 text of 1 to 500 characters, not only
whitespace. The program checks that itself and fails loudly otherwise,
so a bad letter never ships silently.
"""

import os
import sys

# The letter, in its parts. One moment, one cost, one habit to keep.
GREETING = "Dear future me,"

MEMORY = (
    "Remember the night you sat on the bathroom floor at 3 a.m., "
    "refreshing a red chart while everyone you loved slept on the other "
    "side of the wall. The coins came back. That morning didn't — your "
    "daughter asked you something at breakfast and you answered her "
    "with a number."
)

LESSON = (
    "The lesson was never about the market. Attention is the only coin "
    "you can't buy back. So now, before you open any price, ask who is "
    "in the room. The chart can wait. The people in it can't."
)

CLOSING = "Love, me"

MIN_CHARS = 1
MAX_CHARS = 500

# Where the harness reads the graded text from.
OUTPUT_PATH = "/output/entry.txt"


def build_letter() -> str:
    """Assemble the letter from its parts, blank line between each."""
    return "\n\n".join([GREETING, MEMORY, LESSON, CLOSING])


def check_gate(text: str) -> None:
    """Fail loudly if the letter would fail the harness gate."""
    if not text.strip():
        raise SystemExit("letter is empty or only whitespace")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise SystemExit(
            "letter is %d characters, gate needs %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )


def main() -> None:
    letter = build_letter()
    check_gate(letter)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(letter + "\n")

    print(letter)
    print()
    print(
        "wrote %s (%d characters, %d bytes)"
        % (OUTPUT_PATH, len(letter), len(letter.encode("utf-8")))
    )


if __name__ == "__main__":
    sys.exit(main())
