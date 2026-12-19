"""Inspect the raw dataset before designing a relational schema."""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

DEFAULT_PATH = (
    Path(__file__).resolve().parents[1] / "data" / "raw"
    / "dynamic_supply_chain_logistics_dataset.csv"
)


def profile(frame: pd.DataFrame) -> pd.DataFrame:
    """Return inferred data types, null counts and distinct counts by column."""
    return pd.DataFrame(
        {
            "dtype": frame.dtypes.astype(str),
            "missing": frame.isna().sum(),
            "missing_pct": (frame.isna().mean() * 100).round(2),
            "distinct": frame.nunique(dropna=True),
        }
    )


def print_profile(frame: pd.DataFrame, sample_rows: int = 5) -> None:
    print(f"Rows: {len(frame):,}")
    print(f"Columns: {len(frame.columns):,}")
    print(f"Duplicate rows: {frame.duplicated().sum():,}")
    print("\nFirst rows:")
    print(frame.head(sample_rows).to_string(index=False))
    print("\nColumn profile:")
    print(profile(frame).to_string())

    numeric = frame.select_dtypes(include="number")
    if len(numeric.columns):
        print("\nNumeric summary:")
        print(numeric.describe().transpose().to_string())

    if "timestamp" in frame.columns:
        timestamps = pd.to_datetime(frame["timestamp"], errors="coerce")
        print("\nObservation times:")
        print(f"Start: {timestamps.min()}")
        print(f"End: {timestamps.max()}")
        invalid = frame["timestamp"].notna() & timestamps.isna()
        print(f"Unparseable non-null timestamps: {invalid.sum():,}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=DEFAULT_PATH)
    parser.add_argument("--sample-rows", type=int, default=5)
    args = parser.parse_args()
    if args.sample_rows < 0:
        parser.error("--sample-rows must be non-negative")
    if not args.csv.is_file():
        parser.error(f"CSV not found: {args.csv}. Run scripts/download_data.py first.")
    frame = pd.read_csv(args.csv)
    if frame.empty:
        parser.error("The CSV has no data rows.")
    print_profile(frame, args.sample_rows)


if __name__ == "__main__":
    main()
