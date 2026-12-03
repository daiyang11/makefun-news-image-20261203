#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261203 bounty.

Copies the pre-generated image output/entry.png (1024x1024 PNG, built by
generate.py) to /output/entry.png.

Standard library only: the grader runs Python 3.13 with nothing installed,
so this script imports nothing beyond os, shutil and sys, never touches the
network, and writes the same bytes on every run.
"""

import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "output", "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        print(f"error: source image not found: {src}", file=sys.stderr)
        return 1
    if os.path.abspath(dst) == os.path.abspath(src):
        # No output dir was given and /output does not exist: never
        # overwrite the source; write to a fresh temp dir instead.
        import tempfile

        out_dir = tempfile.mkdtemp(prefix="news-image-")
        dst = os.path.join(out_dir, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    with open(dst, "rb") as f:
        head = f.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        print(f"error: output is not a valid PNG: {dst}", file=sys.stderr)
        return 1

    size = os.path.getsize(dst)
    print(f"Wrote {dst} {size} bytes ({size // 1024} KiB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
