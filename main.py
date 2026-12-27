#!/usr/bin/env python3
"""Write the shopfront picture to /output/entry.png.

The picture (600x800 portrait) is drawn by make_image.py and committed
as shopfront.png; this program copies it out, stdlib only, no network.
If the shop name or number issued on The Street differs, edit the
constants at the top of make_image.py, rerun it, and recommit.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shopfront.png")
assert os.path.getsize(SRC) <= 1024 * 1024  # gate: at most 1 MiB


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        shutil.copyfile(SRC, out)
    except OSError:
        shutil.copyfile(SRC, "entry.png")


if __name__ == "__main__":
    main()
