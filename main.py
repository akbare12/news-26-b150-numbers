#!/usr/bin/env python3
"""news-26 b150 entry runner (standard library only).

Copies the pre-rendered ``entry.png`` from this repository into the
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``out``).

The image itself is rendered at build time by ``gen.py`` (Pillow), which is
committed alongside this file; this runner deliberately imports nothing
beyond the standard library so it runs in the grader's stdlib-only
environment. It also refuses to run when the source image is missing or
over the competition's 1 MiB size cap.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SRC):
        raise SystemExit("missing source image: %s (run gen.py first)" % SRC)
    if os.path.getsize(SRC) > 1048576:
        raise SystemExit("entry.png exceeds the 1 MiB cap")
    dst_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(dst_dir, "entry.png")
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copyfile(SRC, dst)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
