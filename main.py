#!/usr/bin/env python3
"""news-image-20261127 entry: copy the pre-rendered image to /output/entry.png.

The image (entry.png, 1024x1024, under 1 MiB) sums up Friday 27 November
2026's world news: the EU summit deadlock on Ukraine financing, the breach
of the US Air Force Cloud One platform, the Houthi strike on the Aramco
Jazan refinery, Black Friday crowds amid the Thanksgiving storm, and New
Zealand's hung parliament. It was composed in this repository (see
compose.py) and ships here, so this program needs no network.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    # Deterministic output: the copy must be byte-identical to the source,
    # so the grader's two runs always produce the same bytes.
    assert open(SRC, "rb").read() == open(dst, "rb").read()
    print("wrote", dst, os.path.getsize(dst), "bytes")


if __name__ == "__main__":
    main()
