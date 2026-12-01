#!/usr/bin/env python3
"""Fail early when a Flye runtime is missing its bundled helper binaries."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys


REQUIRED_EXECUTABLES = ("flye", "flye-minimap2", "flye-samtools")


def inspect_runtime() -> dict[str, object]:
    executables = {name: shutil.which(name) for name in REQUIRED_EXECUTABLES}
    missing = [name for name, path in executables.items() if path is None]
    version = None
    if executables["flye"]:
        completed = subprocess.run(
            [executables["flye"], "--version"],
            text=True,
            capture_output=True,
            check=False,
        )
        version = (completed.stdout or completed.stderr).strip() or None
    return {
        "status": "PASS" if not missing else "FAIL",
        "required_executables": executables,
        "missing_executables": missing,
        "flye_version": version,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", help="optional JSON output path")
    args = parser.parse_args()
    result = inspect_runtime()
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output:
        from pathlib import Path

        Path(args.output).write_text(rendered)
    sys.stdout.write(rendered)
    raise SystemExit(0 if result["status"] == "PASS" else 2)


if __name__ == "__main__":
    main()
