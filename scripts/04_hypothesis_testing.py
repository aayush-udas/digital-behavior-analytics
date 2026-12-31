"""
Digital Behavior in Higher Education
Stage 04: Statistical Hypothesis Testing

Author: Aayush Udas

Performs a pooled independent two-sample t-test,
evaluates statistical assumptions, and verifies
formula-based calculations against SciPy.

Results are exploratory due to sampling limitations
and unresolved concerns about response authenticity.
"""

import logging
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


# Project configuration
ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = ROOT / "data/processed/final_sample.csv"
OUTPUT_FILE = ROOT / "reports/hypothesis_test.csv"

ALPHA = 0.05
EXPECTED_SAMPLE_SIZE = 15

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

    if not df["laptop_use"].isin(["Yes", "No"]).all():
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
        raise ValueError("Invalid phone check values.")

    logger.info("Sample records loaded: %d", len(df))

    return df


def extract_groups(df: pd.DataFrame) -> tuple:
    """Extract and validate both analytical groups."""

    laptop = df.loc[
        df["laptop_use"] == "Yes",
        "phone_checks",
    ]

    non_laptop = df.loc[
        df["laptop_use"] == "No",
        "phone_checks",
    ]

    for name, group in [
        ("Laptop", laptop),
        ("Non-laptop", non_laptop),
    ]:
        if len(group) != EXPECTED_SAMPLE_SIZE:
            raise ValueError(
                f"{name}: unexpected sample size."
            )

        if group.nunique() < 2:
            raise ValueError(
                f"{name}: insufficient variability."
            )

    logger.info("Both analytical groups validated.")

    return laptop, non_laptop


def check_assumptions(
    laptop: pd.Series,
    non_laptop: pd.Series,
) -> dict:
    """Evaluate normality and variance assumptions."""

    shapiro_a = stats.shapiro(laptop)
    shapiro_b = stats.shapiro(non_laptop)

    levene = stats.levene(
        laptop,
        non_laptop,
        center="median",
    )

    diagnostics = {
        "laptop_skewness": laptop.skew(),
        "non_laptop_skewness": non_laptop.skew(),
        "laptop_shapiro_p": shapiro_a.pvalue,
        "non_laptop_shapiro_p": shapiro_b.pvalue,
        "levene_p_value": levene.pvalue,
    }

    logger.info(
        "Laptop Shapiro-Wilk p-value: %.6f",
        shapiro_a.pvalue,
    )

    logger.info(
        "Non-laptop Shapiro-Wilk p-value: %.6f",
        shapiro_b.pvalue,
    )

    logger.info(
        "Levene's test p-value: %.6f",
        levene.pvalue,
    )

    if shapiro_a.pvalue < ALPHA:
        logger.warning(
            "Laptop group departs from normality."
        )

    if shapiro_b.pvalue < ALPHA:
        logger.warning(
            "Non-laptop group departs from normality."
        )

    if levene.pvalue < ALPHA:
        logger.warning(
            "Evidence of unequal population variances."
        )
    else:
        logger.info(
            "Insufficient evidence of unequal variances."
        )

    logger.warning(
        "Independence and response authenticity "
        "cannot be established by these tests."
    )

    return diagnostics


def perform_t_test(
    laptop: pd.Series,
    non_laptop: pd.Series,
) -> dict:
    """Perform and verify the pooled two-sample t-test."""

    n1 = len(laptop)
    n2 = len(non_laptop)

    mean1 = laptop.mean()
    mean2 = non_laptop.mean()

    var1 = laptop.var(ddof=1)
    var2 = non_laptop.var(ddof=1)

    mean_difference = mean1 - mean2

    degrees_of_freedom = n1 + n2 - 2

    pooled_variance = (
        (n1 - 1) * var1
        + (n2 - 1) * var2
    ) / degrees_of_freedom

    pooled_std = np.sqrt(pooled_variance)

    standard_error = pooled_std * np.sqrt(
        1 / n1 + 1 / n2
    )

    if (
        not np.isfinite(standard_error)
        or standard_error <= 0
    ):
        raise ValueError("Invalid standard error.")

    manual_t = mean_difference / standard_error

    test = stats.ttest_ind(
        laptop,
        non_laptop,
        equal_var=True,
        alternative="two-sided",
    )

    t_statistic = test.statistic
    p_value = test.pvalue

    if not np.isfinite([t_statistic, p_value]).all():
        raise ValueError("Non-finite test results.")

    critical_t = stats.t.ppf(
        1 - ALPHA / 2,
        degrees_of_freedom,
    )

    if not np.isclose(manual_t, t_statistic):
        raise ValueError(
            "Formula-based and SciPy results do not match."
        )

    logger.info(
        "Formula-based and SciPy calculations match."
    )

    return {
        "test_method": "Pooled Independent Two-Sample t-Test",
        "test_type": "Two-tailed",
        "laptop_sample_size": n1,
        "non_laptop_sample_size": n2,
        "laptop_mean": mean1,
        "non_laptop_mean": mean2,
        "laptop_std": np.sqrt(var1),
        "non_laptop_std": np.sqrt(var2),
        "laptop_variance": var1,
        "non_laptop_variance": var2,
        "mean_difference": mean_difference,
        "pooled_variance": pooled_variance,
        "pooled_std": pooled_std,
        "standard_error": standard_error,
        "degrees_of_freedom": degrees_of_freedom,
        "lower_critical_t": -critical_t,
        "upper_critical_t": critical_t,
        "t_statistic": t_statistic,
        "formula_based_t": manual_t,
        "p_value": p_value,
        "alpha": ALPHA,
    }


def interpret_results(p_value: float) -> dict:
    """Determine the statistical hypothesis decision."""

    if p_value <= ALPHA:
        decision = "Reject H0"

        conclusion = (
            "Under the test assumptions, there is sufficient "
            "statistical evidence of a difference between "
            "the population means at the 5% significance level."
        )
    else:
        decision = "Do not reject H0"

        conclusion = (
            "Under the test assumptions, there is insufficient "
            "statistical evidence of a difference between "
            "the population means at the 5% significance level."
        )

    return {
        "decision": decision,
        "conclusion": conclusion,
    }


def export_results(
    results: dict,
    file_path: Path,
) -> None:
    """Export statistical results to a structured CSV."""

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    pd.DataFrame([results]).to_csv(
        file_path,
        index=False,
    )

    logger.info(
        "Hypothesis report exported: %s",
        file_path.name,
    )


def main() -> None:
    """Execute the statistical hypothesis testing stage."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s",
    )

    logger.info(
        "Starting Stage 04: Hypothesis Testing"
    )

    df = load_data(INPUT_FILE)

    laptop, non_laptop = extract_groups(df)

    diagnostics = check_assumptions(
        laptop,
        non_laptop,
    )

    results = perform_t_test(
        laptop,
        non_laptop,
    )

    results.update(diagnostics)

    results.update(
        interpret_results(results["p_value"])
    )

    print("\nHYPOTHESIS TEST RESULTS")
    print("=" * 60)

    print("H0: mu1 = mu2")
    print("Ha: mu1 != mu2")
    print("Test: Pooled independent two-sample t-test")
    print(f"Significance level: {ALPHA}")

    for key in [
        "laptop_mean",
        "non_laptop_mean",
        "mean_difference",
        "pooled_variance",
        "pooled_std",
        "standard_error",
        "degrees_of_freedom",
        "lower_critical_t",
        "upper_critical_t",
        "formula_based_t",
        "t_statistic",
        "p_value",
    ]:
        label = key.replace("_", " ").title()
        print(f"{label}: {results[key]:.6f}")

    print(f"\nDecision: {results['decision']}")
    print(f"Conclusion: {results['conclusion']}")

    print("=" * 60, flush=True)

    logger.warning(
        "The pooled method is retained from the original "
        "academic analysis. Interpret results cautiously "
        "due to nonnormality, voluntary sampling, and "
        "unresolved data provenance."
    )

    export_results(results, OUTPUT_FILE)

    logger.info(
        "Hypothesis testing completed successfully."
    )


if __name__ == "__main__":
    main()