"""Entry point for the make.fun News Image 5 December 2026 bounty.

Standard-library only. Copies the pre-built entry.png next to this
file into $MAKEFUN_OUTPUT_DIR/entry.png ATOMICALLY: the copy is
written to a temp file in the same directory, its SHA-256 is verified
against the source, and only then is it renamed into place with
os.replace — entry.png is never left half-written. A failed
verification deletes the temp file and exits non-zero; no corrupt
output is ever left behind. No network, no clock, no randomness: two
runs produce byte-identical output.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    # Fail-fast validation of the source BEFORE any copy: the file
    # must exist, must not be empty, and must be a real PNG (magic
    # bytes). A missing or corrupt source aborts with a clear error
    # before anything is written to the output directory.
    if not os.path.isfile(src):
        print("source entry.png not found: %s" % src, file=sys.stderr)
        return 1
    if os.path.getsize(src) == 0:
        print("source entry.png is empty: %s" % src, file=sys.stderr)
        return 1
    with open(src, "rb") as _f:
        _magic = _f.read(8)
    if _magic != b"\x89PNG\r\n\x1a\n":
        print("source entry.png is not a PNG file: %s" % src,
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    # Atomic copy: write to a temp file in the same directory, verify
    # its sha256 against the source, then rename it into place with
    # os.replace — entry.png is never left half-written.
    tmp = os.path.join(out_dir, ".entry.png.tmp")
    shutil.copyfile(src, tmp)
    src_hash = _sha256(src)
    tmp_hash = _sha256(tmp)
    if src_hash != tmp_hash:
        try:
            os.remove(tmp)
        except OSError:
            pass
        print("integrity check FAILED: copied entry.png does not match "
              "the source (src sha256 %s, tmp sha256 %s); corrupt "
              "temp file removed, no entry.png written"
              % (src_hash, tmp_hash), file=sys.stderr)
        return 1
    os.replace(tmp, dst)
    dst_hash = _sha256(dst)
    print("wrote %s (%d bytes, sha256 %s)"
          % (dst, os.path.getsize(dst), dst_hash))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
