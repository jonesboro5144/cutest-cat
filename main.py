#!/usr/bin/env python3
"""Cutest Cat Picture Showdown entry: write the AI-generated detective-cat
picture to /output/entry.png (the gate accepts a whole PNG or JPEG there)."""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "cat.jpg")
OUT = "/output/entry.png"

os.makedirs("/output", exist_ok=True)
shutil.copyfile(SRC, OUT)
print(f"wrote {OUT}: {os.path.getsize(OUT)} bytes")
sys.exit(0)
