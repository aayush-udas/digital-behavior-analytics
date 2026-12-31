# Data Dictionary

## 1. Overview

This document defines the datasets, variables,
data types, validation rules, and transformations
used throughout the Digital Behavior Analytics
pipeline.

The data architecture consists of three layers:

- Raw data
- Cleaned data
- Analytical sample

Statistical reports and visualizations are generated
from the final analytical sample.

## 2. Data Architecture

```mermaid
flowchart TD
    A[Raw Survey Data] --> B[Cleaning and Validation]
    B --> C[Cleaned Survey Data]
    C --> D[Random Sampling]
    D --> E[Final Analytical Sample]
    E --> F[Descriptive Statistics]
    E --> G[Hypothesis Testing]
    E --> H[Data Visualization]
    F --> H
    G --> H
```

## 3. Dataset Inventory

| Dataset | Location | Records | Access |
|---|---|---:|---|
| Original survey data | data/raw/Untitled form.csv | 50 | Private |
| Cleaned survey data | data/processed/cleaned_survey_data.csv | 44 | Private |
| Final analytical sample | data/processed/final_sample.csv | 30 | Private |
| Descriptive statistics | reports/descriptive_statistics.csv | 2 | Subject to review |
| Hypothesis test | reports/hypothesis_test.csv | 1 | Subject to review |

Record counts correspond to the original academic
research dataset.

## 4. Raw Data Schema

The original Google Forms dataset contains six
columns. During ingestion, the original column
headers are standardized to the following names.

| Column | Logical Data Type | Description |
|---|---|---|
| timestamp | String | Survey submission timestamp |
| college_student | Categorical | College student eligibility |
| laptop_use | Categorical | Classroom laptop usage |
| phone_checks | Integer | Nonacademic smartphone checks |
| class_count | Integer | Number of classes attended |
| class_minutes | Integer | Total classroom duration in minutes |

The current ingestion script assumes the original
Google Forms column order.

## 5. Variable Definitions

### timestamp

- Type: String
- Source: Google Forms submission metadata
- Purpose: Original submission reference
- Transformation: Removed during de-identification
- Access classification: Private

### college_student

- Type: Categorical
- Accepted values: Yes, No
- Purpose: Participant eligibility screening
- Validation: Must contain a recognized category
- Filtering rule: Retain only Yes responses

### laptop_use

- Type: Categorical
- Accepted values: Yes, No
- Purpose: Primary analytical grouping variable

Yes indicates laptop usage during at least one
class on the participant's most recent day of classes.

No indicates no laptop usage during any class
on that day.

### phone_checks

- Type: Nonnegative integer
- Minimum accepted value: 0
- Purpose: Primary quantitative outcome variable
- Unit: Number of nonacademic smartphone checks

Nonacademic activity includes social media,
entertainment, personal messages, and other
activities unrelated to academic work.

### class_count

- Type: Positive integer
- Minimum accepted value: 1
- Purpose: Contextual research variable
- Unit: Number of classes attended

### class_minutes

- Type: Positive integer
- Minimum accepted value: 1
- Purpose: Contextual research variable
- Unit: Minutes

Class count and classroom duration are retained
in the processed datasets but are not controlled
for in the primary hypothesis test.

## 6. Cleaned Data Schema

The cleaned dataset contains the following fields:

| Column | Logical Data Type | Nullable |
|---|---|---|
| participant_id | String | No |
| college_student | Categorical | No |
| laptop_use | Categorical | No |
| phone_checks | Integer | No |
| class_count | Integer | No |
| class_minutes | Integer | No |

### participant_id

- Type: String
- Format: S001, S002, S003, ...
- Generation: Sequential identifier
- Purpose: Internal record identification
- Constraint: Unique within the generated dataset

Participant identifiers are generated after
eligibility filtering and timestamp removal
is performed before export.

These identifiers do not independently establish
participant identity or submission authenticity.

## 7. Data Transformation Rules

| Operation | Transformation |
|---|---|
| Column standardization | Rename six source columns |
| Test submission removal | Remove configured first record |
| Category normalization | Trim whitespace and standardize capitalization |
| Eligibility filtering | Retain eligible college students |
| Numeric conversion | Convert quantitative fields to numeric values |
| Numeric validation | Reject missing, non-finite, fractional, or invalid values |
| Matching response detection | Flag records with matching response values |
| Identifier generation | Assign sequential participant IDs |
| De-identification | Remove submission timestamps |
| Export | Write cleaned CSV dataset |

Matching responses are not automatically deleted
because identical answers do not necessarily
indicate duplicate submissions.

## 8. Analytical Sample Schema

The final analytical sample preserves the same
column structure as the cleaned dataset.

| Group | Available Records | Selected Records | Seed |
|---|---:|---:|---:|
| Laptop Users | 26 | 15 | 42 |
| Non-Laptop Users | 18 | 15 | 43 |
| Total | 44 | 30 | — |

Sampling is performed without replacement.

Participant identifiers are retained from the
cleaned dataset and must remain unique within
the analytical sample.

## 9. Descriptive Statistics Report Schema

**File:** reports/descriptive_statistics.csv

**Granularity:** One record per analytical group.

| Column | Description |
|---|---|
| Group | Analytical group name |
| Sample Size | Number of sampled observations |
| Mean | Arithmetic mean |
| Standard Deviation | Sample standard deviation |
| Median | Middle observation value |
| Mode | Most frequently occurring value or values |
| Minimum | Smallest observation |
| Maximum | Largest observation |
| Range | Maximum minus minimum |
| Standard Error | Standard error of the sample mean |
| Margin of Error | Confidence interval margin |
| 90% CI Lower | Lower confidence interval boundary |
| 90% CI Upper | Upper confidence interval boundary |
| Variance | Sample variance |
| Q1 | First quartile |
| Q3 | Third quartile |
| IQR | Interquartile range |
| Lower Fence | Lower outlier detection boundary |
| Upper Fence | Upper outlier detection boundary |
| Outlier Count | Number of observations outside the fences |

The Mode field is exported as text and may contain
multiple values or the label No mode.

## 10. Hypothesis Test Report Schema

**File:** reports/hypothesis_test.csv

**Granularity:** One record per hypothesis test.

| Column | Description |
|---|---|
| test_method | Statistical test name |
| test_type | Direction of the hypothesis test |
| laptop_sample_size | Laptop group sample size |
| non_laptop_sample_size | Non-laptop group sample size |
| laptop_mean | Laptop group mean |
| non_laptop_mean | Non-laptop group mean |
| laptop_std | Laptop group sample standard deviation |
| non_laptop_std | Non-laptop group sample standard deviation |
| laptop_variance | Laptop group sample variance |
| non_laptop_variance | Non-laptop group sample variance |
| mean_difference | Laptop mean minus non-laptop mean |
| pooled_variance | Combined variance estimate |
| pooled_std | Pooled standard deviation |
| standard_error | Standard error of the mean difference |
| degrees_of_freedom | Degrees of freedom |
| lower_critical_t | Lower rejection boundary |
| upper_critical_t | Upper rejection boundary |
| t_statistic | SciPy-calculated t-statistic |
| formula_based_t | Formula-based t-statistic |
| p_value | Two-tailed probability value |
| alpha | Significance threshold |
| laptop_skewness | Laptop group sample skewness |
| non_laptop_skewness | Non-laptop group sample skewness |
| laptop_shapiro_p | Laptop group normality test p-value |
| non_laptop_shapiro_p | Non-laptop group normality test p-value |
| levene_p_value | Variance equality test p-value |
| decision | Statistical hypothesis decision |
| conclusion | Statistical interpretation |

## 11. Data Quality Rules

| Rule ID | Validation Rule | Failure Behavior |
|---|---|---|
| DQ-001 | Input file must exist | Stop execution |
| DQ-002 | Dataset must not be empty | Stop execution |
| DQ-003 | Raw dataset must contain six columns | Stop execution |
| DQ-004 | Eligibility categories must be valid | Stop execution |
| DQ-005 | Eligible laptop categories must be valid | Stop execution |
| DQ-006 | Eligible numeric values must be finite | Stop execution |
| DQ-007 | Eligible numeric values must be whole numbers | Stop execution |
| DQ-008 | Phone checks must be nonnegative | Stop execution |
| DQ-009 | Class count must be positive | Stop execution |
| DQ-010 | Class duration must be positive | Stop execution |
| DQ-011 | Participant IDs must be present and unique | Stop execution |
| DQ-012 | Each group must support the required sample size | Stop execution |
| DQ-013 | Final sample must contain 15 records per group | Stop execution |
| DQ-014 | Each hypothesis test group must have variability | Stop execution |
| DQ-015 | Formula-based and SciPy t-statistics must agree | Stop execution |
| DQ-016 | Matching response records | Log for review |

Validation rules are distributed across the
individual pipeline stages.

A failed processing stage terminates the automated
pipeline with a nonzero exit code.

## 12. Data Lineage

| Stage | Input | Output |
|---|---|---|
| 01 — Cleaning | Original survey CSV | Cleaned survey CSV |
| 02 — Sampling | Cleaned survey CSV | Final sample CSV |
| 03 — Descriptive Analysis | Final sample CSV | Descriptive statistics CSV |
| 04 — Hypothesis Testing | Final sample CSV | Hypothesis test CSV |
| 05 — Visualization | Final sample and statistical reports | Five PNG visualizations |

The pipeline executes sequentially through
run_pipeline.py.

## 13. Data Privacy and Governance

Original survey records and participant-level
processed datasets are intended to remain private.

The project uses the following safeguards:

- Removal of submission timestamps.
- Sequential internal participant identifiers.
- Exclusion of raw datasets from version control.
- Exclusion of processed datasets from version control.
- Separation of analytical code and research data.

Aggregate reports and visualizations require
appropriate review before public distribution.

Individual observation plots may reveal
participant-level values and require particular care.

Removing timestamps and assigning identifiers
does not guarantee complete anonymization.

## 14. Data Provenance

The original dataset originated from a voluntary
Google Forms survey conducted for an undergraduate
statistics research project.

Some response patterns resembled previously
generated practice examples, raising unresolved
concerns about response authenticity.

Schema validation, matching response detection,
and computational reproducibility do not establish
the authenticity of the underlying observations.

The dataset and its analytical outputs must
therefore be interpreted within these limitations.

## 15. Related Documentation

- [Research Methodology](research_methodology.md)
- [Research Findings](research_findings.md)
- [Project Overview](../README.md)

---

**Author:** Aayush Udas

**Project:** Digital Behavior Analytics

**Academic Origin:** MA235 Final Research Project,
Fall 2026
