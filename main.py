#!/usr/bin/env python3
"""Entry writer for One Egg, One Legendary Breakfast.

The program copies the breakfast image bundled in this repository to
entry.png inside the directory named by MAKEFUN_OUTPUT_DIR (default
/output). It uses only the Python standard library and always writes
the same bytes.

The dish stretches a single egg into a golden tornado omelette, its
ribbons swirled over a mound of fried rice, with a glossy sauce
drizzle, rising steam, and chopped spring onions, served on a white
plate on a rustic wooden table in morning light. The bundled image is a whole PNG, 896 by 896
pixels and 1,030,441 bytes, inside the gate of at most 1 MiB and
1024 by 1024 pixels. The writer checks the PNG signature and the size
before writing, and refuses to write anything else.
"""

import os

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
