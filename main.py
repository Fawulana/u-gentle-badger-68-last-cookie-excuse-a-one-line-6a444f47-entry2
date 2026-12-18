#!/usr/bin/env python3
"""Last Cookie Excuse: write one deterministic excuse line.

The defence is simple arithmetic: Santa is offered cookies at every
house on Earth, while the speaker has exactly one kitchen. Eating the
last Christmas cookie merely evens the score.
"""

import os

LINE = (
    "Santa gets cookies at every house on Earth; I have one kitchen, "
    "so I ate the last Christmas cookie. Fair's fair."
)


def output_path():
    """Return the grader path, falling back to the working directory."""
    preferred = "/output/entry.txt"
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return preferred
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    # Gate guard: the sealed scorer accepts 1 to 120 characters.
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
