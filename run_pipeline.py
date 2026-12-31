"""
Digital Behavior in Higher Education
Automated Data Analytics Pipeline

Author: Aayush Udas

Orchestrates the complete analytical workflow,
monitors execution time, and stops the pipeline
if any processing stage fails.
"""

import logging
import subprocess
import sys
import time
from pathlib import Path


# Project configuration
ROOT = Path(__file__).resolve().parent
SCRIPTS_DIR = ROOT / "scripts"

STAGES = [
    ("Data Cleaning", "01_data_cleaning.py"),
    ("Random Sampling", "02_random_sampling.py"),
    ("Descriptive Statistics", "03_descriptive_statistics.py"),
    ("Hypothesis Testing", "04_hypothesis_testing.py"),
    ("Data Visualization", "05_data_visualization.py"),
]

logger = logging.getLogger(__name__)


def validate_pipeline() -> None:
    """Verify that all required scripts exist."""

    for _, filename in STAGES:
        script = SCRIPTS_DIR / filename

        if not script.is_file():
            raise FileNotFoundError(
                f"Required script not found: {filename}"
            )

    logger.info("All pipeline scripts verified.")


def run_stage(name: str, filename: str) -> float:
    """Execute a pipeline stage and measure its runtime."""

    script = SCRIPTS_DIR / filename

    logger.info("Starting: %s", name)

    start = time.perf_counter()

    subprocess.run(
        [sys.executable, str(script)],
        cwd=ROOT,
        check=True,
    )

    elapsed = time.perf_counter() - start

    logger.info(
        "Completed: %s (%.2f seconds)",
        name,
        elapsed,
    )

    return elapsed


def main() -> int:
    """Execute the complete data analytics pipeline."""

    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)s | %(message)s",
    )

    print("\n" + "=" * 65)
    print("DIGITAL BEHAVIOR IN HIGHER EDUCATION")
    print("AUTOMATED DATA ANALYTICS PIPELINE")
    print("=" * 65, flush=True)

    pipeline_start = time.perf_counter()

    completed_stages = []

    try:
        validate_pipeline()

        for index, (name, filename) in enumerate(
            STAGES,
            start=1,
        ):
            print(
                f"\nSTAGE {index:02d}/{len(STAGES):02d}: "
                f"{name.upper()}",
                flush=True,
            )

            elapsed = run_stage(name, filename)

            completed_stages.append(
                (name, elapsed)
            )

    except (
        subprocess.CalledProcessError,
        OSError,
    ) as error:
        logger.error("Pipeline failed: %s", error)

        logger.error(
            "Completed stages: %d/%d",
            len(completed_stages),
            len(STAGES),
        )

        return 1

    total_time = time.perf_counter() - pipeline_start

    print("\n" + "=" * 65)
    print("PIPELINE EXECUTION SUMMARY")
    print("=" * 65)

    for name, elapsed in completed_stages:
        print(
            f"{name:<30} "
            f"SUCCESS | {elapsed:>6.2f}s"
        )

    print("-" * 65)

    print(
        f"Completed stages: "
        f"{len(completed_stages)}/{len(STAGES)}"
    )

    print(f"Total execution time: {total_time:.2f}s")
    print("Pipeline status: SUCCESS")
    print("=" * 65)

    return 0


if __name__ == "__main__":
    sys.exit(main())