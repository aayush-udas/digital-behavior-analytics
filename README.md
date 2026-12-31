# Digital Behavior Analytics

### An End-to-End Python Data Analytics Pipeline

![Python](https://img.shields.io/badge/Python-3.10-3776AB)
![Pandas](https://img.shields.io/badge/Pandas-2.3.3-150458)
![NumPy](https://img.shields.io/badge/NumPy-2.2.6-013243)
![SciPy](https://img.shields.io/badge/SciPy-1.15.3-8CAAE6)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.10.9-11557C)
![Pipeline](https://img.shields.io/badge/Pipeline-5%20Stages-success)

## Project Overview

Digital Behavior Analytics is an end-to-end Python
analytics pipeline developed to explore the relationship
between classroom laptop usage and nonacademic smartphone
activity in higher education.

Originally developed as an undergraduate statistics
final project at Monroe University, the research has
been extended into a modular, automated, and
computationally reproducible analytics workflow.

The project integrates data ingestion, data quality
validation, reproducible sampling, statistical analysis,
visualization, and pipeline orchestration.

### Research Background

**Research Title:** Digital Behavior in Higher Education

**Subtitle:** A Comparative Analysis of Classroom Laptop
Use and Nonacademic Smartphone Activity

**Academic Origin:** MA235 Final Research Project (Fall 2026)

**Institution:** Monroe University

## Research Question

Is there a difference in the mean number of nonacademic
smartphone checks between college students who use
laptops during classes and those who do not?

## Project Highlights

| Metric | Result |
|---|---:|
| Original survey records | 50 |
| Eligible records | 44 |
| Data retention rate | 88% |
| Analytical sample | 30 |
| Automated processing stages | 5 |
| Statistical reports | 2 |
| Statistical visualizations | 5 |
| Reproducible random sampling | Implemented |
| Output hash consistency checks | Passed |

## Research Findings

The original academic project investigated the
relationship between classroom laptop usage and
nonacademic smartphone activity.

The statistical workflow successfully generated
descriptive statistics, confidence intervals,
hypothesis test results, and five visualizations.

Original numerical findings are retained locally
pending further data provenance and publication review.

This public repository focuses on the technical
implementation and computational reproducibility
of the analytical workflow.

See [Research Findings](docs/research_findings.md)
for additional information.

## Pipeline Architecture

```mermaid
flowchart TD
    A[Raw Survey Data] --> B[01 - Data Cleaning]
    B --> C[02 - Random Sampling]
    C --> D[03 - Descriptive Statistics]
    D --> E[04 - Hypothesis Testing]
    E --> F[05 - Data Visualization]
    F --> G[Statistical Reports and Visualizations]
```

### Processing Stages

| Stage | Component | Function |
|---|---|---|
| 01 | Data Cleaning | Ingestion, validation, filtering and de-identification |
| 02 | Random Sampling | Fixed-seed sampling without replacement |
| 03 | Descriptive Statistics | Summary statistics, confidence intervals and outliers |
| 04 | Hypothesis Testing | Statistical diagnostics and pooled two-sample t-test |
| 05 | Data Visualization | Automated statistical visualization generation |

The entire workflow is executed through a centralized
pipeline orchestrator with structured logging,
execution timing, and fail-fast error handling.

## Technology Stack

| Technology | Application |
|---|---|
| Python 3.10.11 | Core programming language |
| Pandas | Data ingestion and transformation |
| NumPy | Numerical computation |
| SciPy | Statistical analysis and hypothesis testing |
| Matplotlib | Statistical visualization |
| Seaborn | Distribution visualization |
| pathlib | Portable file management |
| logging | Pipeline execution monitoring |
| subprocess | Processing stage orchestration |
| SHA-256 | Output reproducibility verification |
| Google Forms | Original survey collection |
| Visual Studio Code | Development environment |

## Statistical Methodology

The analytical workflow implements:

- Descriptive statistical analysis
- Student's t confidence intervals
- Interquartile range and outlier detection
- Reproducible random sampling
- Shapiro-Wilk normality testing
- Median-centered Levene's variance testing
- Sample skewness analysis
- Pooled independent two-sample t-testing
- Formula-based and SciPy calculation cross-validation

## Data Visualizations

The pipeline generates five statistical visualizations
as high-resolution, 300 DPI PNG files.

| Visualization | Analytical Purpose |
|---|---|
| Mean comparison | Compare group means and 90% confidence intervals |
| Boxplot | Examine distributions and identify outliers |
| Histogram | Compare frequency distributions |
| Individual observations | Examine participant-level variation |
| Hypothesis test | Illustrate the t-distribution and rejection regions |

Research visualizations are subject to privacy
and data-sharing review before public distribution.

## Repository Structure

```text
digital-behavior-analytics/
├── data/
│   ├── raw/
│   │   └── .gitkeep
│   └── processed/
│       └── .gitkeep
├── docs/
│   ├── research_methodology.md
│   ├── research_findings.md
│   └── data_dictionary.md
├── scripts/
│   ├── 01_data_cleaning.py
│   ├── 02_random_sampling.py
│   ├── 03_descriptive_statistics.py
│   ├── 04_hypothesis_testing.py
│   └── 05_data_visualization.py
├── .gitignore
├── README.md
├── requirements.txt
└── run_pipeline.py
```

The structure above represents the intended public
repository.

Processed datasets, statistical reports, and
visualizations are generated during pipeline execution.

Original research data and restricted analytical
outputs are retained locally and excluded from
version control.

## Installation and Setup

### Prerequisites

- Python 3.10.11 recommended
- Git
- Compatible input dataset

### 1. Clone the Repository

```bash
git clone https://github.com/aayush-udas/digital-behavior-analytics.git
cd digital-behavior-analytics
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Prepare the Input Dataset

The original survey dataset is private and is not
included in the public repository.

The current implementation expects a compatible
CSV file at:

```text
data/raw/Untitled form.csv
```

The input must contain six columns in the following
order:

```text
timestamp
college_student
laptop_use
phone_checks
class_count
class_minutes
```

The original research configuration removes the
first record as an identified test submission.

For alternative datasets, review this configuration
before executing the pipeline.

Each eligible analytical group must contain at least
15 valid observations.

See the Data Dictionary for complete schema and
validation requirements.

### 6. Execute the Pipeline

```bash
python run_pipeline.py
```

The pipeline automatically generates processed
datasets, statistical reports, and visualizations.

A standalone public demonstration dataset is not
currently included.

## Performance and Reproducibility

| Validation Metric | Result |
|---|---|
| Processing stages | 5 |
| Successful local processing stages | 5/5 |
| Recorded local execution time | 5.82 seconds |
| Processed datasets generated | 2 |
| Statistical reports generated | 2 |
| Visualizations generated | 5 |
| SHA-256 differences across tested local runs | 0 |

Computational reproducibility is supported through:

- Fixed random seeds
- Pinned primary dependencies
- Deterministic processing
- Structured input validation
- Automated execution
- Output hash comparisons

Execution time and exact output hashes may vary
across operating systems and dependency versions.

Computational reproducibility does not establish
the authenticity of the underlying survey responses.

## Research Documentation

| Document | Description |
|---|---|
| [Research Methodology](docs/research_methodology.md) | Research design, sampling and statistical methods |
| [Research Findings](docs/research_findings.md) | Analytical scope, technical outcomes and research limitations |
| [Data Dictionary](docs/data_dictionary.md) | Dataset schemas, validation rules and data lineage |

## Data Privacy and Governance

The project separates analytical code from
participant-level research data.

Privacy safeguards include:

- Removal of submission timestamps
- Sequential internal participant identifiers
- Raw dataset exclusions
- Processed dataset exclusions
- Review of research outputs before public release

These safeguards reduce disclosure risks but do not
guarantee complete anonymization.

## Research Limitations

The original academic analysis is subject to:

- Small analytical sample size
- Voluntary response sampling
- Self-reported smartphone activity
- Potential selection and response biases
- Uncontrolled classroom duration and class count
- Departure from normality in the laptop group
- Unresolved response authenticity concerns

Some response patterns resembled previously generated
practice examples, and their authenticity could not
be independently established.

Consequently, the research findings remain exploratory
and should not be interpreted as validated
population-level evidence.

The project primarily demonstrates the application
of data processing, statistical programming,
visualization, and pipeline automation.

## Future Enhancements

- Configurable pipeline parameters
- Public synthetic demonstration dataset
- Automated unit and integration testing
- Continuous integration with GitHub Actions
- SQL database integration
- Interactive analytics dashboard
- Additional statistical sensitivity analyses

## Author

**Aayush Udas**

Computer Information Systems Undergraduate

CompTIA Cloud+ Certified

Data Engineering & Analytics Enthusiast

[LinkedIn](https://www.linkedin.com/in/aayush-udas-1b3485276/) |
[GitHub](https://github.com/aayush-udas)

---

Developed as an academic research project and extended
into a professional data analytics portfolio project.
