#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun bounty entry.

Writes one AI-generated picture of a kitten to
$MAKEFUN_OUTPUT_DIR/entry.png: a tiny ginger kitten with huge amber
eyes, curled inside an oversized cream knitted sweater, its face and
two paws poking out, in warm golden morning light.

The picture (kitten.jpg, 1024x1024, JPEG, 201740 bytes) was generated
in the build session for this bounty and ships in this repository; the
program copies its bytes verbatim to the output path, so two runs
write byte-identical files. The gate accepts a PNG or JPEG at
entry.png, at most 1 MiB and 1024 by 1024 pixels.

Standard library only; no network access; reads only kitten.jpg next
to this file and writes only to MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

ASSET = "kitten.jpg"
MAX_BYTES = 1048576


def validate_image(data: bytes) -> None:
    """Fail loudly if the picture breaks the bounty gate (a whole JPEG,
    at most 1 MiB) instead of submitting a bad entry."""
    if not data.startswith(b"\xff\xd8\xff"):
        raise ValueError("kitten.jpg is not a JPEG")
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("kitten.jpg is truncated (no JPEG end marker)")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, must be at most {MAX_BYTES}")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, ASSET), "rb") as f:
        data = f.read()
    validate_image(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
