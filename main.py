#!/usr/bin/env python3
"""Deliver the 4 December 2026 front page to the grader's output folder.

The picture itself was drawn earlier on the build machine and ships in this
repository as ``entry.png``.  This runner's only job is to hand that exact
file over, untouched, so the bytes the judge sees are the bytes we drew.

It stays inside the standard library on purpose: the grading container
installs nothing and has no network, so a stray third-party import would
kill the run before it starts.  Pillow is therefore only ever probed
inside a guarded block, and the copy path that actually runs needs
nothing but ``shutil``.
"""

from __future__ import annotations

import os
import shutil
import sys

# The first eight bytes of every PNG file, in order.  Checking them
# before we copy anything means a corrupt or swapped-in file fails
# loudly here instead of shipping a broken picture to the judge.
_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# Name of the picture both in this repository and in the output folder.
_PICTURE_NAME = "entry.png"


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


def _is_real_png(path: str) -> bool:
    """True only when the file opens with the eight PNG magic bytes."""
    with open(path, "rb") as handle:
        head = handle.read(len(_PNG_SIGNATURE))
    return head == _PNG_SIGNATURE


def _hand_over(source: str, target: str) -> None:
    """Copy the picture byte for byte, falling back to plain shutil.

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
    """Copy the front page out and report success or failure."""
    source = _repo_picture_path()
    folder = _destination_folder()
    # The grader hands us a fresh folder, but make sure it exists so the
    # copy never fails on a missing directory.
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, _PICTURE_NAME)

    if not os.path.isfile(source):
        print(f"missing picture: {source}", file=sys.stderr)
        return 1

    if not _is_real_png(source):
        print(f"not a PNG file: {source}", file=sys.stderr)
        return 1

    _hand_over(source, target)
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
