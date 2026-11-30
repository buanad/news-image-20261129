#!/usr/bin/env python3
"""main.py — entry program for make.fun bounty news-image-20261129.

Copies the pre-drawn entry image (entry.png, in this repository) to
/output/entry.png. Standard library only; no network; deterministic:
two runs write identical bytes.

After the copy it verifies the output: the PNG signature (first 8 bytes),
the byte size, and the SHA-256 of the copied file against the source, so
a truncated or corrupted copy fails loudly instead of being graded.
"""
import hashlib
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path("/output") / "entry.png"

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    src_size = SRC.stat().st_size
    dst_size = DST.stat().st_size
    if dst_size != src_size:
        raise SystemExit(
            f"size mismatch after copy: source {src_size} bytes, "
            f"output {dst_size} bytes")
    with open(DST, "rb") as fh:
        head = fh.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        raise SystemExit("output is not a PNG (bad signature)")
    src_hash = sha256_of(SRC)
    dst_hash = sha256_of(DST)
    if src_hash != dst_hash:
        raise SystemExit(
            f"SHA-256 mismatch after copy: source {src_hash}, "
            f"output {dst_hash}")
    print(f"copied {SRC} -> {DST} ({dst_size} bytes, sha256 {dst_hash})")


if __name__ == "__main__":
    main()
