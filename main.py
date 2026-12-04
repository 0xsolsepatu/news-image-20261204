#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261204.

"Sum up 4 December's world news in one image."

The image itself is drawn in advance by render.py (a build-time tool that
runs on the author's machine with Pillow) and shipped in this repository
as entry.png. This program is the only thing the grader runs: it is
standard-library only, uses no network, and copies the finished image
byte for byte to the output directory, so two runs always write the
same bytes.

Output: $MAKEFUN_OUTPUT_DIR/entry.png, falling back to /output/entry.png.
"""

import hashlib
import os
import struct
import sys

SOURCE_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("entry: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_source():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, SOURCE_NAME)
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as exc:
        fail("cannot read %s: %s" % (SOURCE_NAME, exc))


def check_png(data):
    if len(data) < 24 or data[:8] != PNG_MAGIC:
        fail("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        fail("entry.png has no IHDR chunk where expected")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        fail("image is %dx%d, over the 1024x1024 limit" % (width, height))
    if len(data) > MAX_BYTES:
        fail("image is %d bytes, over the 1 MiB limit" % len(data))
    return width, height


def main():
    data = read_source()
    width, height = check_png(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory %s: %s" % (out_dir, exc))
    dest = os.path.join(out_dir, "entry.png")
    try:
        with open(dest, "wb") as handle:
            handle.write(data)
    except OSError as exc:
        fail("cannot write %s: %s" % (dest, exc))
    # Re-read what was written: the two graded runs must be identical,
    # so prove this run's output matches the source byte for byte.
    try:
        with open(dest, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        fail("cannot re-read %s: %s" % (dest, exc))
    if written != data:
        fail("output differs from source after write")
    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s: %dx%d, %d bytes, sha256 %s"
          % (dest, width, height, len(data), digest))


if __name__ == "__main__":
    main()
