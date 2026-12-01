#!/usr/bin/env python3
"""Write the coffee-buddy art entry to the grader's output directory.

Copies the shipped coffee-buddy.png byte-for-byte to <output>/entry.png,
then reads it back and verifies the bytes match.
"""
import os
import struct
import sys

SOURCE_NAME = "coffee-buddy.png"
ENTRY_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def check_png(data):
    """Gate: whole PNG, square, at most 1024x1024, at most 1 MiB."""
    if len(data) > MAX_BYTES:
        return "gate failed: image over 1 MiB"
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return "gate failed: not a PNG"
    if len(data) < 33 or data[12:16] != b"IHDR":
        return "gate failed: no IHDR"
    width, height = struct.unpack(">II", data[16:24])
    if width != height or width > MAX_SIDE or height < 1:
        return "gate failed: image must be square and at most 1024x1024"
    return None


def output_dir():
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, SOURCE_NAME), "rb") as f:
        data = f.read()
    problem = check_png(data)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, ENTRY_NAME)
    with open(out_path, "wb") as f:
        f.write(data)
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        print("verify failed: output bytes differ", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
