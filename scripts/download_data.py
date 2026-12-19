"""Retrieve the tutorial's original dataset and preserve the raw CSV."""
from __future__ import annotations

import hashlib
import shutil
from pathlib import Path

DATASET = "datasetengineer/logistics-and-supply-chain-dataset"
FILENAME = "dynamic_supply_chain_logistics_dataset.csv"
ROOT = Path(__file__).resolve().parents[1]
DESTINATION = ROOT / "data" / "raw" / FILENAME


def sha256(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def main() -> None:
    if DESTINATION.is_file():
        print(f"Already present: {DESTINATION}")
    else:
        import kagglehub

        downloaded = Path(kagglehub.dataset_download(DATASET))
        candidates = (
            [downloaded] if downloaded.is_file() and downloaded.name == FILENAME
            else list(downloaded.rglob(FILENAME))
        )
        if len(candidates) != 1 or not candidates[0].is_file():
            raise SystemExit(
                f"Expected exactly one {FILENAME}; found {len(candidates)}. "
                f"Inspect the downloaded dataset at {downloaded}."
            )
        DESTINATION.parent.mkdir(parents=True, exist_ok=True)
        # Avoid replacing an existing raw file. Download to a temporary path
        # first so interrupted copies do not look like completed downloads.
        temporary = DESTINATION.with_suffix(".csv.part")
        shutil.copyfile(candidates[0], temporary)
        temporary.replace(DESTINATION)
        print(f"Downloaded: {DESTINATION}")

    print(f"Bytes: {DESTINATION.stat().st_size:,}")
    print(f"SHA-256: {sha256(DESTINATION)}")


if __name__ == "__main__":
    main()
