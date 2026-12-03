"""Verify the three distributed data files against the committed manifest."""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    release = ROOT / "release"
    manifest = json.loads((release / "manifest.json").read_text())
    paths = [
        release / "name_sex_counts.csv.gz",
        release / "name_sex_counts.parquet",
        ROOT / "data/name_sex_counts.rda",
    ]
    if set(manifest["files"]) != {path.name for path in paths}:
        raise SystemExit("Expected checksums for the CSV, Parquet and R files")
    for path in paths:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if digest != manifest["files"][path.name]:
            raise SystemExit(f"Checksum mismatch for {path.name}")
        print(f"{path.name} OK")


if __name__ == "__main__":
    main()
