#!/usr/bin/env python3
"""Entry program for make.fun competition news-image-20261128 (v3).

The picture ships in this repository as entry.png (drawn at build
time by draw_v3.py from the dated stories logged in NOTES.md).  This
program's single job is to place an exact copy of that file at
<output>/entry.png, where <output> is $MAKEFUN_OUTPUT_DIR when the
variable is set and /output otherwise.  Standard library only, no
network access, and every run writes the same bytes.

Local check:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import struct
import sys

BYTE_CAP = 1048576
SIDE_CAP = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
CHUNK = 65536


def header_dimensions(head):
    """Return (width, height) parsed from a PNG IHDR, else None."""
    if len(head) < 24:
        return None
    if head[:8] != PNG_SIGNATURE or head[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", head[16:24])


def report_limit_problems(path):
    """Warn on stderr about any gate limit the picture exceeds."""
    size = os.path.getsize(path)
    if size > BYTE_CAP:
        print("main.py: entry.png is %d bytes, over the %d cap"
              % (size, BYTE_CAP), file=sys.stderr)
    with open(path, "rb") as handle:
        dims = header_dimensions(handle.read(32))
    if dims is None:
        print("main.py: entry.png does not start with a PNG header",
              file=sys.stderr)
    elif dims[0] > SIDE_CAP or dims[1] > SIDE_CAP:
        print("main.py: entry.png is %dx%d, over %dpx"
              % (dims[0], dims[1], SIDE_CAP), file=sys.stderr)


def copy_picture(source, target):
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)


def main():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(repo_dir, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    copy_picture(source, target)
    report_limit_problems(target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
