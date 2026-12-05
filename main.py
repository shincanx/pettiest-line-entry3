#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Pettiest Line a Program Ever Delivered".

Prints the one-line entry. When MAKEFUN_OUTPUT_DIR is set, the line is
also written to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "The printer waited until my deadline to admit it had been out of ink since Tuesday."

MAX_CHARS = 140


def main() -> None:
    # The bounty caps the entry at one line of at most 140 characters.
    assert "\n" not in LINE and len(LINE) <= MAX_CHARS, "entry line over the cap"
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
