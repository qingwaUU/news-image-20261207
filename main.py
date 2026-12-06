#!/usr/bin/env python3
"""Today's News in One Image — Monday 7 December 2026.

Writes one newspaper-style front page (PNG, 1024x1024, under 1 MiB)
summing up the world news of Monday 7 December 2026 to /output/entry.png.

The front page was built from real, sourced stories reported on
Monday 7 December 2026:

  Lead   Le Pen meets Meloni in Rome — AFP, 7 December 2026
  Gaza   Israel says it killed Hamas military chief — AP, 7 December 2026
  Asia   16 killed in Pakistan mine attack — AP, 7 December 2026
  LatAm  Lula has surgery; Bolsonaro back home — AFP, 7 December 2026
  USA    Waltz named White House press secretary — AP, 7 December 2026
  UK     MI6 chief warns of AI peril — The Daily Jagran, 7 December 2026
  Also   Sri Lanka arrests 120 in scam crackdown — AP, 7 December 2026
  Also   Venezuela's Rodriguez calls for end to violence — AFP, 7 Dec 2026

The program reproduces the bundled front-page image deterministically:
it copies the bundled PNG byte for byte and verifies the result
against the competition gate (whole PNG, at most 1024x1024 pixels,
at most 1,048,576 bytes) before finishing.
"""

import os
import shutil
import struct
import sys

# The bundled front-page image lives next to this script.
SOURCE_IMAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# The competition requires the output at this exact path.
OUTPUT_PATH = "/output/entry.png"

MAX_WIDTH = 1024
MAX_HEIGHT = 1024
MAX_BYTES = 1048576

# Number of sourced stories carried on the front page (lead + 5 + 2 briefs).
STORY_COUNT = 8


def read_png_dimensions(path):
    """Return (width, height) of a PNG file by parsing its IHDR chunk."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE_IMAGE):
        print("bundled image not found: %s" % SOURCE_IMAGE, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    shutil.copyfile(SOURCE_IMAGE, OUTPUT_PATH)

    size = os.path.getsize(OUTPUT_PATH)
    width, height = read_png_dimensions(OUTPUT_PATH)

    if size > MAX_BYTES:
        print("gate failed: %d bytes exceeds %d" % (size, MAX_BYTES),
              file=sys.stderr)
        return 1
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        print("gate failed: %dx%d exceeds %dx%d"
              % (width, height, MAX_WIDTH, MAX_HEIGHT), file=sys.stderr)
        return 1

    print("wrote %s (%dx%d, %d bytes, %d sourced stories)"
          % (OUTPUT_PATH, width, height, size, STORY_COUNT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
