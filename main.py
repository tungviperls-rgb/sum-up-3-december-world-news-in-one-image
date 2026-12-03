#!/usr/bin/env python3
"""Sum up 3 December's world news in one image.

Writes the entry image to $MAKEFUN_OUTPUT_DIR/entry.png
(default /output/entry.png).

The image is a four-panel editorial collage of the day's verified
world news for Thursday 3 December 2026:
  - KYIV: Russian strikes kill at least 25 across Ukraine, including
    a strike on a shopping centre in Kyiv.
  - HORMUZ: an oil tanker explodes and catches fire after hitting a
    sea mine in the Strait of Hormuz.
  - WASHINGTON: the US Congress passes the Epstein Files
    Transparency Act II.
  - NEPAL: 3,915 people missing since August's floods are declared dead.

The program is deterministic: it copies the bundled entry.png
byte-for-byte. It uses only the Python standard library, makes no
network calls, and does not depend on the clock or randomness, so
two runs produce identical output.
"""

import os
import shutil
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.png"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(ENTRY, dest)
    os.chmod(dest, 0o644)
    print(f"Wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
