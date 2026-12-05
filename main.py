"""Entry point for the make.fun News Image 5 December 2026 bounty.

Standard-library only. Copies the pre-built entry.png next to this
file into $MAKEFUN_OUTPUT_DIR/entry.png, then verifies the copy's
integrity by comparing the SHA-256 of the destination against the
source; a mismatch fails loudly (non-zero exit) instead of leaving a
corrupt output behind. No network, no clock, no randomness: two runs
produce byte-identical output.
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
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    src_hash = _sha256(src)
    dst_hash = _sha256(dst)
    if src_hash != dst_hash:
        try:
            os.remove(dst)
        except OSError:
            pass
        print("integrity check FAILED: copied entry.png does not match "
              "the source (src sha256 %s, dst sha256 %s); corrupt "
              "output removed" % (src_hash, dst_hash), file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)"
          % (dst, os.path.getsize(dst), dst_hash))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
