"""Coffee Buddy art entry runner.

Copies the bundled artwork into the grader output directory after
checking that the PNG is well formed and within the size limits.
Only the standard library is used, and the only environment input
is MAKEFUN_OUTPUT_DIR, which selects where entry.png is written.
"""

import os
import struct
import sys
from pathlib import Path

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_EDGE_PX = 1024
MAX_FILE_BYTES = 1_048_576


def fail(message: str) -> "SystemExit":
    print(f"error: {message}", file=sys.stderr)
    return SystemExit(1)


def check_png(data: bytes) -> None:
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file: bad 8-byte signature")
    if len(data) < 24:
        raise ValueError("PNG file too short to hold an IHDR chunk")
    if data[12:16] != b"IHDR":
        raise ValueError("first PNG chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width != height:
        raise ValueError(f"image must be square, got {width}x{height}")
    if width > MAX_EDGE_PX or height > MAX_EDGE_PX:
        raise ValueError(
            f"image edge {width}px exceeds the {MAX_EDGE_PX}px limit"
        )
    if len(data) > MAX_FILE_BYTES:
        raise ValueError(
            f"image is {len(data)} bytes, over the {MAX_FILE_BYTES} byte limit"
        )


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "coffee-buddy.png"
    try:
        blob = source.read_bytes()
    except OSError as exc:
        print(f"error: cannot read {source}: {exc}", file=sys.stderr)
        return 1

    try:
        check_png(blob)
    except ValueError as exc:
        print(f"error: PNG gate failed: {exc}", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.png"
        target.write_bytes(blob)
        written = target.read_bytes()
    except OSError as exc:
        print(f"error: cannot write output: {exc}", file=sys.stderr)
        return 1

    if written != blob:
        print("error: written entry.png differs from coffee-buddy.png",
              file=sys.stderr)
        return 1

    print(f"wrote {len(blob)} bytes to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
