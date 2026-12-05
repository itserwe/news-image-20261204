#!/usr/bin/env python3
"""Deliver the revised 4 December 2026 front page to the grader.

Revision (5 Dec 2026): Papua leads at 26pt in a 420px column, drop-cap
ink aligned, pins 1/2 unswapped, DATE CHECK box removed, map narrowed
to 221px, 4 secondary headlines shortened so none truncates.  The picture
was drawn on the build machine and ships in this repository as
``entry.png``; this runner hands that exact file over, untouched, so the
bytes the judge sees are the bytes we drew.

Standard library only: the grading container installs nothing and has no
network, so a stray third-party import would kill the run before it
starts.  Pillow is only ever probed inside a guarded block, and the copy
path that actually runs needs nothing but ``shutil``.  PNG dimensions are
read from the IHDR chunk with ``struct``, never through Pillow.
"""

from __future__ import annotations

import os
import shutil
import struct
import sys

# The first eight bytes of every PNG file, in order.
_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# Name of the picture both in this repository and in the output folder.
_PICTURE_NAME = "entry.png"

# The competition cap for the entry image, and the page size we drew.
_MAX_BYTES = 1024 * 1024
_EXPECTED_WIDTH = 1024
_EXPECTED_HEIGHT = 1024


def _repo_picture_path() -> str:
    """Point at the picture that lives next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, _PICTURE_NAME)


def _destination_folder() -> str:
    """Resolve where the grader wants the picture, honouring its env var."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    return os.path.join(os.getcwd(), "output")


def _png_dimensions(path: str) -> tuple[int, int]:
    """Read (width, height) from the PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != _PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")
    if head[12:16] != b"IHDR":
        raise ValueError("not a PNG file: first chunk is not IHDR")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def _check_picture(path: str) -> None:
    """Fail loudly unless the shipped picture is a 1024x1024 PNG under 1 MiB."""
    if not os.path.isfile(path):
        raise FileNotFoundError(f"missing picture: {path}")
    size = os.path.getsize(path)
    if size > _MAX_BYTES:
        raise ValueError(f"picture too big: {size} bytes > {_MAX_BYTES}")
    width, height = _png_dimensions(path)
    if (width, height) != (_EXPECTED_WIDTH, _EXPECTED_HEIGHT):
        raise ValueError(
            f"wrong page size: {width}x{height}, "
            f"expected {_EXPECTED_WIDTH}x{_EXPECTED_HEIGHT}"
        )


def _hand_over(source: str, target: str) -> None:
    """Copy the picture byte for byte.

    Pillow gets a chance first only as a courtesy: if it happens to be
    installed it can confirm the file opens as an image, but the copy
    itself is always done with ``shutil`` so the bytes never change.
    """
    try:
        from PIL import Image  # type: ignore

        with Image.open(source) as picture:
            picture.verify()
    except ImportError:
        # No Pillow in the grading container: expected, carry on.
        pass
    shutil.copyfile(source, target)


def run() -> int:
    """Validate the front page, copy it out, report success or failure."""
    source = _repo_picture_path()
    folder = _destination_folder()
    # The grader hands us a fresh folder, but make sure it exists so the
    # copy never fails on a missing directory.
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, _PICTURE_NAME)

    try:
        _check_picture(source)
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"bad picture: {exc}", file=sys.stderr)
        return 1

    _hand_over(source, target)
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
