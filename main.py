#!/usr/bin/env python3
"""Write the one-line AI roast this entry submits.

The grader reads /output/entry.txt and checks it holds 1 to 140
characters of UTF-8 on a single line. This program assembles the
roast from its three beats, validates the result against that gate,
and writes it out. ENTRY_OUTPUT overrides the destination so the
entry can be tested without touching a shared /output directory.
"""

import os
import sys

MAX_CHARACTERS = 140
DEFAULT_DESTINATION = "/output/entry.txt"

# The roast, beat by beat: the feat of memory, the lapse, the excuse.
BEATS = [
    "My AI remembers all 400 pages I pasted at 3 a.m.",
    "forgets my name by lunch",
    "and calls that a context window, not a personality.",
]


def assemble(beats):
    parts = []
    for index, beat in enumerate(beats):
        if index == 0:
            parts.append(beat)
        else:
            parts.append(", " + beat)
    return "".join(parts)


def validate(line):
    problems = []
    if line.strip() == "":
        problems.append("the line is blank")
    if len(line) > MAX_CHARACTERS:
        problems.append(
            "the line runs to %d characters, past the %d cap"
            % (len(line), MAX_CHARACTERS)
        )
    if "\n" in line or "\r" in line:
        problems.append("the line breaks across rows")
    return problems


def destination():
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    if os.path.isdir("/output"):
        return DEFAULT_DESTINATION
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    line = assemble(BEATS)
    problems = validate(line)
    if problems:
        for problem in problems:
            print("invalid roast: " + problem, file=sys.stderr)
        return 1
    path = destination()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
        handle.write("\n")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
