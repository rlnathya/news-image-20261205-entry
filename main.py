#!/usr/bin/env python3
"""Entry point for the make.fun bounty "Sum up 5 December's world news
in one image" (news-image-20261205).

The front page is rendered offline by build_image.py and shipped in this
folder as entry.png. This program only copies that file into the output
directory requested by the harness, so the result is fully deterministic:
no network, no clock, no randomness, no rendering at run time.

Usage:
    MAKEFUN_OUTPUT_DIR=/path/to/out python3 main.py
    # writes /path/to/out/entry.png (default ./out/entry.png)
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png is missing; run build_image.py first.", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.join(HERE, "out"))
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
