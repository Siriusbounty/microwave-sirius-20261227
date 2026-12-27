#!/usr/bin/env python3
"""The Abandoned 0:03 — one polite rule for the office microwave."""

import os

LINE = (
    "Please cancel your leftover seconds: the next lunch deserves a fresh "
    "start, not your abandoned 0:03 and a beep with trust issues."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
