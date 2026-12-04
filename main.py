#!/usr/bin/env python3
"""The World Today — Friday 4 December 2026.

make.fun news-image entry (news-image-20261204). The front page (entry.png)
was drawn in the build session with Pillow. At grading time the container
has only the Python standard library, so this program must not depend on
Pillow: if Pillow is importable it is ignored, and the pre-drawn entry.png
shipped in this repo is copied to the output directory with shutil, then
verified there (size match and PNG signature) before reporting success.

Output goes only to $MAKEFUN_OUTPUT_DIR (default /output). Nothing is
written to the repo directory, which the grader mounts read-only.
"""

import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

try:
    import PIL  # noqa: F401  (only to detect availability; never used)
    HAVE_PIL = True
except ImportError:
    HAVE_PIL = False


def fail(msg):
    sys.stderr.write("error: %s\n" % msg)
    return 2


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        return fail("source missing: %s" % src)
    expected_size = os.path.getsize(src)
    # The page is pre-drawn; copy it byte-for-byte whether or not Pillow
    # happens to be installed, so the output is identical in both cases.
    try:
        shutil.copyfile(src, dst)
    except OSError as exc:
        return fail("copy failed: %s -> %s (%s)" % (src, dst, exc))
    # Verify the output is a complete, intact copy before reporting success.
    if not os.path.isfile(dst):
        return fail("output missing after copy: %s" % dst)
    actual_size = os.path.getsize(dst)
    if actual_size != expected_size:
        return fail(
            "size mismatch: copied %d bytes, expected %d (%s)"
            % (actual_size, expected_size, dst)
        )
    with open(dst, "rb") as fh:
        header = fh.read(len(PNG_SIGNATURE))
    if header != PNG_SIGNATURE:
        return fail("invalid PNG signature in output: %s" % dst)
    if HAVE_PIL:
        sys.stderr.write("note: Pillow present but unused; copied entry.png\n")
    sys.stderr.write(
        "copied %d bytes -> %s (PNG signature verified)\n"
        % (actual_size, dst)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
