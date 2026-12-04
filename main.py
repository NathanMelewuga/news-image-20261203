#!/usr/bin/env python3
"""News-image entry program: write the day's news summary image to the
grader output folder.

The image itself (entry.png, a newspaper-style front page summing up
Thursday 3 December 2026 world news) is rendered at build time and held
in this repository; this program only hands it over, byte for byte.
No network, no randomness, no clock: two runs write identical bytes.

Run:  MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import sys

NAME = "entry.png"


def main() -> int:
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if not bot_dir:
        bot_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    src = os.path.join(bot_dir, NAME)
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, NAME)
    try:
        shutil.copyfile(src, dst)
    except OSError as err:
        print(f"Could not copy {NAME} from {bot_dir}: {err}", file=sys.stderr)
        return 1

    # Verify the copy landed intact: read both files back and compare bytes.
    # A truncated or mismatched copy must fail loudly instead of handing
    # the judge a broken image.
    with open(src, "rb") as f:
        source_bytes = f.read()
    with open(dst, "rb") as f:
        copied_bytes = f.read()
    if source_bytes != copied_bytes:
        print(f"{NAME} copy mismatch: output bytes differ from source",
              file=sys.stderr)
        return 1
    # The judge only accepts a real image: check the PNG signature and
    # the 1 MiB size cap before reporting success, so a corrupt or
    # oversized file fails here instead of being scored as invalid.
    if not copied_bytes.startswith(b"\x89PNG\r\n\x1a\n"):
        print(f"{NAME} is not a valid PNG file", file=sys.stderr)
        return 1
    if len(copied_bytes) > 1024 * 1024:
        print(f"{NAME} exceeds the 1 MiB limit: {len(copied_bytes)} bytes",
              file=sys.stderr)
        return 1
    print(f"Verified {NAME}: {len(copied_bytes)} bytes copied intact.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
