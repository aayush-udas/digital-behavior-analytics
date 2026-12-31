"""
Digital Behavior in Higher Education
Stage 01: Data Cleaning and Validation

Author: Aayush Udas

Extracts, validates, transforms, and de-identifies
survey responses for statistical analysis.

Data provenance remains subject to verification.
Validation does not establish response authenticity.
"""

import logging
from pathlib import Path

import numpy as np
import pandas as pd


# Project configuration
ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = ROOT / "data/raw/Untitled form.csv"
OUTPUT_FILE = ROOT / "data/processed/cleaned_survey_data.csv"

# Original research configuration:
# First record was identified as a test submission.
TEST_ROW_INDEX = 0

COLUMNS = [
    "timestamp",
    "college_student",
    "laptop_use",
    "phone_checks",
    "class_count",
    "class_minutes",
]

NUMERIC_COLUMNS = [
    "phone_checks",
    "class_count",
    "class_minutes",
]

logger = logging.getLogger(__name__)


def load_data(file_path: Path) -> pd.DataFrame:
    """Load the original survey dataset."""

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Input dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("The input dataset is empty.")

    if len(df.columns) != len(COLUMNS):
        raise ValueError(
            f"Expected {len(COLUMNS)} columns, "
            f"found {len(df.columns)}."
        )

    # Original Google Forms column order is assumed.
    df.columns = COLUMNS

    logger.info("Original records: %d", len(df))

    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize responses and filter eligible records."""

    df = df.copy()

    # Remove the previously identified test submission.
    if TEST_ROW_INDEX not in df.index:
        raise ValueError("Configured test record not found.")

    df = df.drop(index=TEST_ROW_INDEX)

    logger.info("Test records removed: 1")

    # Standardize categorical responses.
    for column in ["college_student", "laptop_use"]:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
            .str.title()
        )

    if not df["college_student"].isin(["Yes", "No"]).all():
        raise ValueError("Invalid eligibility responses found.")

    # Retain eligible college students.
    df = df.loc[df["college_student"] == "Yes"].copy()

    if df.empty:
        raise ValueError("No eligible responses found.")

    logger.info("Eligible records: %d", len(df))

    # Convert numerical responses.
    for column in NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce",
        )

    return df


def validate_data(df: pd.DataFrame) -> None:
    """Validate numerical and categorical survey responses."""

    numeric = df[NUMERIC_COLUMNS]

    invalid = (
        numeric.isna().any(axis=1)
        | (~np.isfinite(numeric)).any(axis=1)
        | (numeric % 1 != 0).any(axis=1)
        | (df["phone_checks"] < 0)
        | (df["class_count"] <= 0)
        | (df["class_minutes"] <= 0)
        | (~df["laptop_use"].isin(["Yes", "No"]))
    )

    invalid_count = int(invalid.sum())

    logger.info("Invalid records: %d", invalid_count)

    if invalid_count:
        raise ValueError(
            f"{invalid_count} invalid records detected. "
            "Review the source dataset before continuing."
        )

    # Matching answers do not necessarily indicate duplicates.
    matching = df.duplicated(
        subset=[
            "college_student",
            "laptop_use",
            "phone_checks",
            "class_count",
            "class_minutes",
        ],
        keep=False,
    )

    logger.info(
        "Matching response records: %d",
        matching.sum(),
    )

    logger.warning(
        "Response authenticity is not independently verified."
    )


def deidentify_data(df: pd.DataFrame) -> pd.DataFrame:
    """Remove timestamps and assign sequential participant IDs."""

    df = df.reset_index(drop=True).copy()

    df.insert(
        0,
        "participant_id",
        [f"S{i:03d}" for i in range(1, len(df) + 1)],
    )

    return df.drop(columns=["timestamp"])


def export_data(
    df: pd.DataFrame,
    file_path: Path,
) -> None:
    """Export the processed dataset."""

    file_path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(file_path, index=False)

    logger.info("Dataset exported: %s", file_path.name)


def main() -> None:
    """Execute the data cleaning pipeline."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s",
    )

    logger.info("Starting Stage 01: Data Cleaning")

    raw = load_data(INPUT_FILE)

    cleaned = clean_data(raw)

    validate_data(cleaned)

    cleaned = deidentify_data(cleaned)

    logger.info(
        "Laptop users: %d",
        (cleaned["laptop_use"] == "Yes").sum(),
    )

    logger.info(
        "Non-laptop users: %d",
        (cleaned["laptop_use"] == "No").sum(),
    )

    logger.info(
        "Data retention rate: %.2f%%",
        len(cleaned) / len(raw) * 100,
    )

    export_data(cleaned, OUTPUT_FILE)

    logger.info("Data cleaning completed successfully.")


if __name__ == "__main__":
    main()