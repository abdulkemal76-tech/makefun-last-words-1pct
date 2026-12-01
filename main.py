#!/usr/bin/env python3
"""Last Words at 1 Percent -- make.fun entry.

Writes the phone's final line, spoken as its battery hits 1%, to
/output/entry.txt. One line, under 200 characters, in the phone's own
voice: a small, specific goodbye to one person, at one named time.
"""

import os

# The phone's last words, assembled from its own pieces so each part
# earns its place: the hour, the battery, the image, the name.
HOUR = "2:13 a.m."
BATTERY = "1%"
LAST_IMAGE = "your ex's name in the search bar"
NAME = "Sam"


def build_last_words(hour: str, battery: str, image: str, name: str) -> str:
    """Compose the single farewell line from its named parts."""
    opening = f"{hour} At {battery}, the last thing I will ever show you"
    middle = f"is {image}."
    closing = f"You're welcome, {name}."
    return " ".join([opening, middle, closing])


def check_line(line: str) -> None:
    """The gate: one line, 1 to 200 characters, not only whitespace.

    Also the brief's own demands: the line must say the battery level
    out loud and carry its named hour, or it is not a phone speaking
    its last words at 1%.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 limit")
    if BATTERY not in line:
        raise ValueError("entry never says its battery level")
    if HOUR not in line:
        raise ValueError("entry never names its hour")


def main() -> None:
    line = build_last_words(HOUR, BATTERY, LAST_IMAGE, NAME)
    check_line(line)
    # The grader runs the program in its own sandbox; the entry path is
    # /output/entry.txt there, but an env override keeps local runs honest.
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)} characters -> {out_path})")


if __name__ == "__main__":
    main()
