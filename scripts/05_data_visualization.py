"""
Digital Behavior in Higher Education
Stage 05: Statistical Data Visualization

Author: Aayush Udas

Generates five publication-quality visualizations
from the analytical sample and statistical reports.

Results are exploratory and subject to unresolved
data provenance and sampling limitations.
"""

import logging
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib

# Non-interactive backend for automated execution.
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


# Project configuration
ROOT = Path(__file__).resolve().parents[1]

SAMPLE_FILE = ROOT / "data/processed/final_sample.csv"
SUMMARY_FILE = ROOT / "reports/descriptive_statistics.csv"
TEST_FILE = ROOT / "reports/hypothesis_test.csv"

OUTPUT_DIR = ROOT / "visualizations"

DPI = 300
RANDOM_SEED = 42

GROUPS = [
    "Laptop Users",
    "Non-Laptop Users",
]

PALETTE = {
    "Laptop Users": "#2563EB",
    "Non-Laptop Users": "#0D9488",
}

logger = logging.getLogger(__name__)


def load_csv(
    path: Path,
    required_columns: set,
) -> pd.DataFrame:
    """Load and validate a required CSV file."""

    if not path.is_file():
        raise FileNotFoundError(
            f"Required file not found: {path}"
        )

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError(f"Empty dataset: {path.name}")

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"{path.name}: missing columns {sorted(missing)}"
        )

    return df


def configure_style() -> None:
    """Configure consistent visualization styling."""

    sns.set_theme(
        style="whitegrid",
        context="notebook",
    )

    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.titleweight": "bold",
        "axes.titlesize": 15,
        "axes.labelsize": 11,
        "font.family": "DejaVu Sans",
        "grid.alpha": 0.25,
    })


def save_figure(
    fig: plt.Figure,
    filename: str,
) -> None:
    """Save a high-resolution visualization."""

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    fig.text(
        0.5,
        0.015,
        "Digital Behavior in Higher Education | Exploratory Statistical Analysis",
        ha="center",
        fontsize=8,
        color="#64748B",
    )

    fig.tight_layout(rect=(0, 0.05, 1, 1))

    fig.savefig(
        OUTPUT_DIR / filename,
        dpi=DPI,
        bbox_inches="tight",
        facecolor="white",
    )

    plt.close(fig)

    logger.info("Visualization exported: %s", filename)


def plot_mean_comparison(
    summary: pd.DataFrame,
) -> None:
    """Compare group means with 90% confidence intervals."""

    summary = (
        summary.set_index("Group")
        .loc[GROUPS]
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(8, 6))

    bars = ax.bar(
        summary["Group"],
        summary["Mean"],
        yerr=summary["Margin of Error"],
        capsize=7,
        color=[PALETTE[group] for group in GROUPS],
        width=0.55,
    )

    for bar, mean, margin in zip(
        bars,
        summary["Mean"],
        summary["Margin of Error"],
    ):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            mean + margin + 1,
            f"{mean:.2f}",
            ha="center",
            fontweight="bold",
        )

    ax.set_title("Average Nonacademic Phone Checks")

    ax.set_ylabel("Mean Number of Phone Checks")
    ax.set_xlabel("Student Group")

    ax.set_ylim(
        0,
        (summary["Mean"] + summary["Margin of Error"]).max()
        * 1.20,
    )

    ax.text(
        0.02,
        0.97,
        "Error bars: 90% confidence intervals",
        transform=ax.transAxes,
        va="top",
        fontsize=9,
    )

    sns.despine(ax=ax)

    save_figure(fig, "01_mean_comparison.png")


def plot_boxplot(df: pd.DataFrame) -> None:
    """Visualize group distributions and IQR outliers."""

    fig, ax = plt.subplots(figsize=(8, 6))

    sns.boxplot(
        data=df,
        x="Group",
        y="phone_checks",
        order=GROUPS,
        hue="Group",
        palette=PALETTE,
        legend=False,
        width=0.5,
        whis=1.5,
        ax=ax,
    )

    ax.set_title(
        "Distribution of Nonacademic Phone Checks"
    )

    ax.set_xlabel("Student Group")
    ax.set_ylabel("Number of Phone Checks")

    sns.despine(ax=ax)

    save_figure(fig, "02_boxplot.png")


def plot_histogram(df: pd.DataFrame) -> None:
    """Visualize frequency distributions using dynamic bins."""

    fig, ax = plt.subplots(figsize=(9, 6))

    bin_width = 10

    upper_limit = max(
        bin_width,
        int(
            np.ceil(
                df["phone_checks"].max() / bin_width
            ) * bin_width
        ),
    )

    bins = np.arange(
        0,
        upper_limit + bin_width,
        bin_width,
    )

    sns.histplot(
        data=df,
        x="phone_checks",
        hue="Group",
        hue_order=GROUPS,
        bins=bins,
        palette=PALETTE,
        multiple="layer",
        alpha=0.5,
        ax=ax,
    )

    ax.set_title("Frequency Distribution of Phone Checks")

    ax.set_xlabel("Number of Phone Checks")
    ax.set_ylabel("Number of Students")

    sns.despine(ax=ax)

    save_figure(fig, "03_histogram.png")


def plot_individual_observations(
    df: pd.DataFrame,
) -> None:
    """Visualize individual observations reproducibly."""

    fig, ax = plt.subplots(figsize=(8, 6))

    rng = np.random.default_rng(RANDOM_SEED)

    for position, group in enumerate(GROUPS):

        values = df.loc[
            df["Group"] == group,
            "phone_checks",
        ]

        jitter = rng.uniform(
            -0.15,
            0.15,
            size=len(values),
        )

        ax.scatter(
            position + jitter,
            values,
            color=PALETTE[group],
            s=50,
            alpha=0.7,
            edgecolors="white",
            linewidths=0.5,
        )

    ax.set_xticks(
        range(len(GROUPS)),
        GROUPS,
    )

    ax.set_xlim(-0.5, len(GROUPS) - 0.5)

    ax.set_title("Individual Smartphone Activity")
    ax.set_xlabel("Student Group")
    ax.set_ylabel("Number of Phone Checks")

    sns.despine(ax=ax)

    save_figure(
        fig,
        "04_individual_observations.png",
    )


def plot_hypothesis_test(
    results: pd.DataFrame,
) -> None:
    """Visualize the t-distribution and rejection regions."""

    if len(results) != 1:
        raise ValueError(
            "Expected exactly one hypothesis test result."
        )

    result = results.iloc[0]

    df = int(result["degrees_of_freedom"])

    critical_lower = float(
        result["lower_critical_t"]
    )

    critical_upper = float(
        result["upper_critical_t"]
    )

    calculated_t = float(result["t_statistic"])
    p_value = float(result["p_value"])
    alpha = float(result["alpha"])

    limit = max(
        4,
        abs(calculated_t) + 1,
        abs(critical_lower) + 1,
        abs(critical_upper) + 1,
    )

    x = np.linspace(-limit, limit, 2000)

    density = stats.t.pdf(x, df)

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.plot(
        x,
        density,
        color="#2563EB",
        linewidth=2,
        label=f"t-distribution (df={df})",
    )

    ax.fill_between(
        x,
        density,
        where=(
            (x >= critical_lower)
            & (x <= critical_upper)
        ),
        color="#2563EB",
        alpha=0.12,
        label="Non-rejection region",
    )

    ax.fill_between(
        x,
        density,
        where=(
            (x <= critical_lower)
            | (x >= critical_upper)
        ),
        color="#DC2626",
        alpha=0.35,
        label="Rejection regions",
    )

    for critical in [
        critical_lower,
        critical_upper,
    ]:
        ax.axvline(
            critical,
            color="#DC2626",
            linestyle="--",
            linewidth=1.5,
        )

        ax.text(
            critical,
            density.max() * 0.05,
            f"{critical:.4f}",
            ha="center",
            fontsize=9,
            color="#DC2626",
        )

    ax.axvline(
        calculated_t,
        color="#0D9488",
        linestyle="--",
        linewidth=2,
        label=f"Calculated t = {calculated_t:.4f}",
    )

    ax.set_title(
        "Pooled Independent Two-Sample t-Test"
    )

    ax.set_xlabel("t-statistic")
    ax.set_ylabel("Probability Density")

    ax.set_ylim(bottom=0)

    ax.text(
        0.02,
        0.97,
        f"p-value = {p_value:.4f}\n"
        f"Significance level = {alpha:.2f}\n"
        f"Decision: {result['decision']}",
        transform=ax.transAxes,
        va="top",
        fontsize=10,
        bbox={
            "facecolor": "white",
            "edgecolor": "#CBD5E1",
            "alpha": 0.9,
        },
    )

    ax.legend(
        loc="upper right",
        fontsize=9,
    )

    sns.despine(ax=ax)

    save_figure(
        fig,
        "05_hypothesis_test.png",
    )


def main() -> None:
    """Execute the visualization pipeline."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s",
    )

    logger.info(
        "Starting Stage 05: Data Visualization"
    )

    df = load_csv(
        SAMPLE_FILE,
        {"laptop_use", "phone_checks"},
    )

    summary = load_csv(
        SUMMARY_FILE,
        {"Group", "Mean", "Margin of Error"},
    )

    results = load_csv(
        TEST_FILE,
        {
            "degrees_of_freedom",
            "lower_critical_t",
            "upper_critical_t",
            "t_statistic",
            "p_value",
            "alpha",
            "decision",
        },
    )

    df["Group"] = df["laptop_use"].map({
        "Yes": "Laptop Users",
        "No": "Non-Laptop Users",
    })

    if df["Group"].isna().any():
        raise ValueError("Invalid group categories.")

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

    if (
        len(summary) != len(GROUPS)
        or set(summary["Group"]) != set(GROUPS)
    ):
        raise ValueError("Invalid summary group records.")

    configure_style()

    plot_mean_comparison(summary)
    plot_boxplot(df)
    plot_histogram(df)
    plot_individual_observations(df)
    plot_hypothesis_test(results)

    logger.info(
        "All five visualizations generated successfully."
    )


if __name__ == "__main__":
    main()