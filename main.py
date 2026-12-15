#!/usr/bin/env python3
"""Quick Fix, Three Days Later — one status line from a cheerfully oblivious agent."""

import os

LINE = (
    "Update: five-minute fix complete! Three days, a new database, a new "
    "billing system, and one small identity crisis later, the button is "
    "blue. It was blue on Monday too, but now it's blue on purpose."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
