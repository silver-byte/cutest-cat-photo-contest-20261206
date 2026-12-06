#!/usr/bin/env python3
"""Copy the contest entry image into the output directory.

This program publishes the contest's `entry.png` (a tiny grey tabby kitten
peeking over a cardboard box) to the directory named by `MAKEFUN_OUTPUT_DIR`,
falling back to `/output`. It creates the destination directory if needed,
validates that the file is a JPEG or PNG, copies it with mode `644`, and
prints the byte count. It exits nonzero if the source is missing or invalid.
"""

import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def copy_entry(src: str, dst: str) -> int:
    with open(src, "rb") as f:
        head = f.read(8)
    if not (head[:3] == b"\xff\xd8\xff" or head[:8] == b"\x89PNG\r\n\x1a\n"):
        print("error: entry.png is not a valid JPEG or PNG image", file=sys.stderr)
        raise ValueError("invalid image header")

    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    return os.path.getsize(dst)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")

    try:
        size = copy_entry(SRC, dest)
    except ValueError:
        return 1
    print(size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
