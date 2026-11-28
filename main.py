#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261128.

Copies the bundled entry.png (the 28 November 2026 broadsheet, drawn by
render.py from the dated stories in NOTES.md) into MAKEFUN_OUTPUT_DIR
(default /output) as entry.png. Standard library only, no network.
Both runs write identical bytes.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
