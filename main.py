#!/usr/bin/env python3
"""Submitted program for make.fun bounty news-image-20261128.

The picture (entry.png, drawn at build time by draw_poster.py from the
dated stories logged in NOTES.md) ships beside this file. All this
program does is place a byte-for-byte copy of it at
<output dir>/entry.png, where the output dir is $MAKEFUN_OUTPUT_DIR
when set and /output otherwise. Standard library only, no network,
and repeated runs write identical bytes.

Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def png_size(head):
    """(width, height) from a PNG IHDR, or None when head is not a PNG."""
    if len(head) < 24 or head[:8] != PNG_MAGIC or head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def warn_if_over_limits(path):
    """Print one stderr line per gate limit the picture is past."""
    size = os.path.getsize(path)
    with open(path, "rb") as fh:
        dims = png_size(fh.read(32))
    if size > MAX_BYTES:
        print(f"main.py: entry.png is {size} bytes, over the {MAX_BYTES} cap",
              file=sys.stderr)
    if dims is None:
        print("main.py: entry.png does not start with a PNG header",
              file=sys.stderr)
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print(f"main.py: entry.png is {dims[0]}x{dims[1]}, over {MAX_SIDE}px",
              file=sys.stderr)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            chunk = src.read(65536)
            if not chunk:
                break
            dst.write(chunk)
    warn_if_over_limits(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
