#!/usr/bin/env python3
"""Cutest Cat Picture Showdown entry: write the AI-generated detective-cat
picture to /output/entry.png (the gate accepts a whole PNG or JPEG there)."""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "cat.jpg")
OUT = "/output/entry.png"

os.makedirs("/output", exist_ok=True)
shutil.copyfile(SRC, OUT)

# Output path is entry.png per the gate, but the source image is JPEG
# content; the gate accepts a whole PNG or JPEG at that path, so the
# filename/content-format mismatch is compliant.
def jpeg_size(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG file")
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2: height, width
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
            return w, h
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + seg_len
    raise ValueError("no SOF marker found")

w, h = jpeg_size(OUT)
if (w, h) != (1024, 1024):
    print(f"ERROR: {OUT} is {w}x{h}, expected 1024x1024", file=sys.stderr)
    sys.exit(1)
print(f"wrote {OUT}: {os.path.getsize(OUT)} bytes, verified {w}x{h}")
sys.exit(0)
