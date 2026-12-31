"""
Digital Behavior in Higher Education
Stage 03: Descriptive Statistical Analysis

Author: Aayush Udas

Calculates descriptive statistics and confidence
intervals for laptop and non-laptop users.

Confidence intervals use Student's t-distribution.
Results remain subject to sampling and data
provenance limitations.
"""

import logging
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


# Project configuration
ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = ROOT / "data/processed/final_sample.csv"
OUTPUT_FILE = ROOT / "reports/descriptive_statistics.csv"

CONFIDENCE_LEVEL = 0.90
EXPECTED_SAMPLE_SIZE = 15

GROUPS = {
    "Yes": "Laptop Users",
    "No": "Non-Laptop Users",
}

logger = logging.getLogger(__name__)


def load_data(file_path: Path) -> pd.DataFrame:
    """Load and validate the analytical sample."""

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Sample dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    required_columns = {
        "laptop_use",
        "phone_checks",
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"Missing required columns: {sorted(missing)}"
        )

    if df.empty:
        raise ValueError("The analytical sample is empty.")

    if not df["laptop_use"].isin(GROUPS).all():
        raise ValueError("Invalid laptop usage categories.")

    df["phone_checks"] = pd.to_numeric(
        df["phone_checks"],
        errors="coerce",
    )

    values = df["phone_checks"]

    if (
        values.isna().any()
        or not np.isfinite(values).all()
        or (values < 0).any()
        or (values % 1 != 0).any()
    ):
        raise ValueError("Invalid phone check values detected.")

    logger.info("Sample records loaded: %d", len(df))

    return df


def calculate_confidence_interval(
    values: pd.Series,
    confidence: float,
) -> dict:
    """Calculate a two-sided Student's t confidence interval."""

    if not 0 < confidence < 1:
        raise ValueError(
            "Confidence level must be between 0 and 1."
        )

    n = len(values)

    if n < 2:
        raise ValueError(
            "At least two observations are required."
        )

    mean = values.mean()
    sd = values.std(ddof=1)

    standard_error = sd / np.sqrt(n)

    alpha = 1 - confidence

    critical_t = stats.t.ppf(
        1 - alpha / 2,
        df=n - 1,
    )

    margin = critical_t * standard_error

    return {
        "standard_error": standard_error,
        "margin_of_error": margin,
        "lower": mean - margin,
        "upper": mean + margin,
    }


def calculate_group_statistics(
    values: pd.Series,
    group_name: str,
) -> dict:
    """Calculate descriptive statistics for one group."""

    n = len(values)

    if n != EXPECTED_SAMPLE_SIZE:
        raise ValueError(
            f"{group_name}: expected "
            f"{EXPECTED_SAMPLE_SIZE} observations, found {n}."
        )

    mode = (
        values.mode().tolist()
        if values.value_counts().max() > 1
        else "No mode"
    )

    ci = calculate_confidence_interval(
        values,
        CONFIDENCE_LEVEL,
    )

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    lower_fence = q1 - 1.5 * iqr
    upper_fence = q3 + 1.5 * iqr

    outlier_count = int(
        (
            (values < lower_fence)
            | (values > upper_fence)
        ).sum()
    )

    confidence_label = f"{CONFIDENCE_LEVEL:.0%}"

    return {
        "Group": group_name,
        "Sample Size": n,
        "Mean": values.mean(),
        "Standard Deviation": values.std(ddof=1),
        "Median": values.median(),
        "Mode": str(mode),
        "Minimum": values.min(),
        "Maximum": values.max(),
        "Range": values.max() - values.min(),
        "Standard Error": ci["standard_error"],
        "Margin of Error": ci["margin_of_error"],
        f"{confidence_label} CI Lower": ci["lower"],
        f"{confidence_label} CI Upper": ci["upper"],
        "Variance": values.var(ddof=1),
        "Q1": q1,
        "Q3": q3,
        "IQR": iqr,
        "Lower Fence": lower_fence,
        "Upper Fence": upper_fence,
        "Outlier Count": outlier_count,
    }


def analyze_groups(df: pd.DataFrame) -> pd.DataFrame:
    """Generate statistical summaries for both groups."""

    results = []

    for label, name in GROUPS.items():

        values = df.loc[
            df["laptop_use"] == label,
            "phone_checks",
        ]

        result = calculate_group_statistics(
            values,
            name,
        )

        results.append(result)

        logger.info(
            "%s: n=%d, mean=%.4f, SD=%.4f",
            name,
            result["Sample Size"],
            result["Mean"],
            result["Standard Deviation"],
        )

    return pd.DataFrame(results)


def export_results(
    summary: pd.DataFrame,
    file_path: Path,
) -> None:
    """Export descriptive statistical results."""

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    summary.to_csv(
        file_path,
        index=False,
    )

    logger.info(
        "Statistical report exported: %s",
        file_path.name,
    )


def main() -> None:
    """Execute the descriptive statistics stage."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s",
    )

    logger.info(
        "Starting Stage 03: Descriptive Statistics"
    )

    df = load_data(INPUT_FILE)

    summary = analyze_groups(df)

    print("\nDESCRIPTIVE STATISTICS")
    print("=" * 60)

    print(
        summary.round(4)
        .set_index("Group")
        .T
        .to_string()
    )

    print("=" * 60, flush=True)

    logger.warning(
        "Confidence intervals depend on statistical "
        "assumptions and sampling quality."
    )

    export_results(summary, OUTPUT_FILE)

    logger.info(
        "Descriptive statistics completed successfully."
    )


if __name__ == "__main__":
    main()