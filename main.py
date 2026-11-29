#!/usr/bin/env python3
"""Entry point for THE SATURDAY GAZETTE (news-image-20261128).

Standard library only. Validates the pre-rendered entry.png and copies it
to $MAKEFUN_OUTPUT_DIR. No Pillow, no network.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

PNG_SIG = b"\x89PNG\r\n\x1a\n"
IEND_TAIL = b"\x00\x00\x00\x00IEND\xaeB`\x82"


def fail(msg):
    print("error: " + msg, file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isfile(SRC):
        return fail("entry.png not found next to main.py")
    with open(SRC, "rb") as f:
        data = f.read()
    if len(data) > 1024 * 1024:
        return fail("entry.png over 1 MiB (%d bytes)" % len(data))
    if data[:8] != PNG_SIG:
        return fail("entry.png is not a PNG")
    if len(data) < 33 or data[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk")
    w, h = struct.unpack(">II", data[16:24])
    if w <= 0 or h <= 0 or w > 1024 or h > 1024:
        return fail("entry.png dimensions %dx%d exceed 1024x1024" % (w, h))
    if data[-12:] != IEND_TAIL:
        return fail("entry.png has no IEND tail")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # verify the copy landed whole before reporting success
    if os.path.getsize(dst) != len(data):
        return fail("copied entry.png size mismatch")
    with open(dst, "rb") as f:
        head = f.read(8)
        f.seek(-12, os.SEEK_END)
        tail = f.read(12)
    if head != PNG_SIG or tail != IEND_TAIL:
        return fail("copied entry.png failed re-check")
    print("wrote %s (%d bytes, %dx%d)" % (dst, len(data), w, h))
    return 0


if __name__ == "__main__":
    sys.exit(main())
