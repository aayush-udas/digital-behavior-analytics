"""
Digital Behavior in Higher Education
Stage 02: Reproducible Random Sampling

Author: Aayush Udas

Selects equal-sized samples from laptop and
non-laptop groups using fixed random seeds.

Random selection occurs within the voluntary
respondent pool, not the general student population.
"""

import logging
from pathlib import Path

import pandas as pd


# Project configuration
ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = ROOT / "data/processed/cleaned_survey_data.csv"
OUTPUT_FILE = ROOT / "data/processed/final_sample.csv"

SAMPLE_SIZE = 15

RANDOM_SEEDS = {
    "Yes": 42,
    "No": 43,
}

logger = logging.getLogger(__name__)


def load_data(file_path: Path) -> pd.DataFrame:
    """Load and validate the cleaned dataset."""

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Cleaned dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    required_columns = {
        "participant_id",
        "laptop_use",
        "phone_checks",
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    if df.empty:
        raise ValueError("The cleaned dataset is empty.")

    if df["participant_id"].isna().any():
        raise ValueError("Missing participant IDs detected.")

    if df["participant_id"].duplicated().any():
        raise ValueError("Duplicate participant IDs detected.")

    if not df["laptop_use"].isin(["Yes", "No"]).all():
        raise ValueError("Invalid laptop usage categories.")

    logger.info("Cleaned records loaded: %d", len(df))

    return df


def sample_group(
    df: pd.DataFrame,
    group: str,
    sample_size: int,
    random_seed: int,
) -> pd.DataFrame:
    """Select a reproducible sample without replacement."""

    if sample_size <= 0:
        raise ValueError("Sample size must be positive.")

    group_data = df.loc[df["laptop_use"] == group]

    available = len(group_data)

    if available < sample_size:
        raise ValueError(
            f"Group {group}: requires {sample_size} records, "
            f"but only {available} are available."
        )

    sample = group_data.sample(
        n=sample_size,
        replace=False,
        random_state=random_seed,
    )

    logger.info(
        "Group %s: %d of %d records selected (seed=%d)",
        group,
        len(sample),
        available,
        random_seed,
    )

    return sample


def create_sample(df: pd.DataFrame) -> pd.DataFrame:
    """Combine equal-sized samples from both groups."""

    samples = []

    for group, seed in RANDOM_SEEDS.items():
        samples.append(
            sample_group(
                df,
                group,
                SAMPLE_SIZE,
                seed,
            )
        )

    return pd.concat(samples, ignore_index=True)


def validate_sample(sample: pd.DataFrame) -> None:
    """Verify sample size and participant uniqueness."""

    expected_total = SAMPLE_SIZE * len(RANDOM_SEEDS)

    if len(sample) != expected_total:
        raise ValueError("Unexpected total sample size.")

    for group in RANDOM_SEEDS:
        count = (sample["laptop_use"] == group).sum()

        if count != SAMPLE_SIZE:
            raise ValueError(
                f"Unexpected sample size for group {group}."
            )

    if sample["participant_id"].duplicated().any():
        raise ValueError(
            "Repeated participant IDs in final sample."
        )

    logger.info("Sample validation passed.")


def export_sample(
    sample: pd.DataFrame,
    file_path: Path,
) -> None:
    """Export the final analytical sample."""

    file_path.parent.mkdir(parents=True, exist_ok=True)

    sample.to_csv(file_path, index=False)

    logger.info("Sample exported: %s", file_path.name)


def main() -> None:
    """Execute the random sampling stage."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s",
    )

    logger.info("Starting Stage 02: Random Sampling")

    df = load_data(INPUT_FILE)

    sample = create_sample(df)

    validate_sample(sample)

    logger.info("Total sample size: %d", len(sample))

    logger.warning(
        "Sampling is limited to the voluntary respondent pool."
    )

    export_sample(sample, OUTPUT_FILE)

    logger.info("Random sampling completed successfully.")


if __name__ == "__main__":
    main()