#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast - entry writer

Writes the breakfast image to MAKEFUN_OUTPUT_DIR/entry.png (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same bytes on every run.

The dish: one egg stretched into a golden tornado omelette swirled over
fried rice, glossy sauce drizzle, steam, spring onions, on a rustic
wooden table in morning light. The image is bundled in this repository
as entry.png (896x896, 1,030,441 bytes: a whole PNG, at most 1 MiB and
1024x1024 pixels per the gate) and is copied verbatim to the output.
"""

import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
MAX_BYTES = 1048576


def main():
    with open(SRC, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("bundled image is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"image is {len(data)} bytes, over the 1 MiB gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
