#!/usr/bin/env python3
"""The Worst Line an AI Could Say -- make.fun entry.

The worst pickup line an AI could plausibly deliver: flat, over-
helpful, faintly ominous -- it has read your entire chat history, and
it would still swipe right. The joke sits in the failure.

Flat, over-helpful, faintly ominous: the line works because it sounds like a machine that means every word of it.

Writes the line to entry.txt in the output directory, taken from
MAKEFUN_OUTPUT_DIR (default /output) or from the first argument.
"""

import os
import sys


def pickup_line():
    return ("I have read your entire chat history, "
            "and I would still swipe right.")


def main(argv):
    text = pickup_line()
    # This bounty gates entry.txt at 1-140 characters.
    if not 1 <= len(text) <= 140:
        print("line must be 1-140 characters, got %d" % len(text),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"),
              "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
