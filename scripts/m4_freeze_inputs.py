#!/usr/bin/env python3
"""Create the deterministic M4 paired-read split and freeze manifest.

The splitter preserves pairs and implements the registered rule in the M4
design: SHA256("m4-hybrid-v1\\t" + canonical_pair_id), first eight hex
characters interpreted as an integer, residues 0-1 held out and 2-9 train.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path


SALT = "m4-hybrid-v1"


def canonical_id(name: str) -> str:
    token = name.rstrip("\n").split()[0]
    if token.startswith("@"):
        token = token[1:]
    if token.endswith("/1") or token.endswith("/2"):
        token = token[:-2]
    return token


def records(path: Path):
    with gzip.open(path, "rt") as handle:
        while True:
            block = [handle.readline() for _ in range(4)]
            if not block[0]:
                return
            if any(not line for line in block) or not block[0].startswith("@"):
                raise ValueError(f"truncated or malformed FASTQ: {path}")
            yield block


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def split_pair(r1: Path, r2: Path, out_dir: Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    outputs = {
        "train_r1": out_dir / f"{r1.stem}.train.R1.fastq.gz",
        "train_r2": out_dir / f"{r2.stem}.train.R2.fastq.gz",
        "heldout_r1": out_dir / f"{r1.stem}.heldout.R1.fastq.gz",
        "heldout_r2": out_dir / f"{r2.stem}.heldout.R2.fastq.gz",
    }
    counts = {key: 0 for key in outputs}
    with ExitStackFiles(outputs) as handles:
        left = records(r1)
        right = records(r2)
        for index, (rec1, rec2) in enumerate(zip(left, right), 1):
            id1 = canonical_id(rec1[0])
            id2 = canonical_id(rec2[0])
            if id1 != id2:
                raise ValueError(f"mate mismatch at pair {index}: {id1} != {id2}")
            value = int(hashlib.sha256(f"{SALT}\t{id1}".encode()).hexdigest()[:8], 16) % 10
            group = "heldout" if value < 2 else "train"
            handles[f"{group}_r1"].writelines(rec1)
            handles[f"{group}_r2"].writelines(rec2)
            counts[f"{group}_r1"] += 1
            counts[f"{group}_r2"] += 1
        if next(left, None) is not None or next(right, None) is not None:
            raise ValueError("R1/R2 contain different numbers of records")
    return {
        "inputs": {key: str(path) for key, path in [("r1", r1), ("r2", r2)]},
        "outputs": {key: str(path) for key, path in outputs.items()},
        "pair_counts": counts,
        "sha256": {key: sha256(path) for key, path in outputs.items()},
    }


class ExitStackFiles:
    def __init__(self, paths):
        self.paths = paths
        self.handles = {}

    def __enter__(self):
        for key, path in self.paths.items():
            # Level 1 keeps the deterministic byte content reproducible while
            # avoiding a multi-hour CPU-bound freeze step on public WGS reads.
            self.handles[key] = gzip.open(path, "wt", compresslevel=1)
        return self.handles

    def __exit__(self, exc_type, exc, tb):
        for handle in self.handles.values():
            handle.close()
        return False


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--r1", type=Path, required=True)
    parser.add_argument("--r2", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--label", required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    args = parser.parse_args()
    result = split_pair(args.r1, args.r2, args.out_dir)
    result.update({
        "label": args.label,
        "rule": {
            "salt": SALT,
            "canonical_id": "first whitespace-delimited token, strip leading @ and terminal /1 or /2",
            "hash": "SHA256(UTF-8(salt + tab + canonical_pair_id))",
            "bucket": "first 8 hex digits as unsigned integer modulo 10; 0-1 heldout, 2-9 train",
            "pair_preservation": True,
        },
    })
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
