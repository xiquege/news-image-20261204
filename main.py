#!/usr/bin/env python3
"""News-image entry: place the day's summary picture where the grader looks.

The picture (entry.png, beside this file) sums up Friday 4 December
2026's world news in a single 1024x1024 image: six stories, each with an
illustration, a headline and a short caption. This program only copies
that file to $MAKEFUN_OUTPUT_DIR/entry.png, or to /output/entry.png when
the variable is unset. It needs no network and writes nothing else.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def main():
    size = os.path.getsize(SOURCE)
    dims = png_size(SOURCE)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
    if dims is None:
        print("entry.png is not a PNG", file=sys.stderr)
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        print(
            f"entry.png is {dims[0]}x{dims[1]} (max {MAX_SIDE}x{MAX_SIDE})",
            file=sys.stderr,
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    # The grader reads the output as another user, so make it readable
    # by everyone, not just the user this program runs as.
    os.chmod(target, 0o644)
    dims_text = f"{dims[0]}x{dims[1]}" if dims else "unknown size"
    print(f"copied entry.png ({size} bytes, {dims_text}) to {target}")


if __name__ == "__main__":
    main()
