# Research Methodology

## 1. Research Background

**Research Title:** Digital Behavior in Higher Education

**Subtitle:** A Comparative Analysis of Classroom Laptop Use
and Nonacademic Smartphone Activity

**Researcher:** Aayush Udas

**Institution:** Monroe University

**Course:** MA235 - Fall 2026

**Instructor:** Professor Rhys Jervis

## 2. Research Objective

This study explores whether nonacademic smartphone activity
differs between college students who use laptops during
classes and those who do not.

The project combines survey-based data collection,
statistical analysis, Python programming, and automated
data processing.

## 3. Research Question

Is there a difference in the mean number of nonacademic
smartphone checks between laptop users and non-laptop
users during their most recent day of classes?

## 4. Research Design

The study follows a quantitative, observational,
comparative research design.

Participants were categorized into two independent
analytical groups based on classroom laptop usage.

| Group | Definition |
|---|---|
| Laptop Users | Students who used a laptop during at least one class |
| Non-Laptop Users | Students who did not use a laptop during any class |

The observational design does not establish causality.

## 5. Data Collection

Data were collected through a voluntary Google Forms
survey targeting college students.

The survey collected information about:

- College student eligibility
- Classroom laptop usage
- Nonacademic smartphone checks
- Number of classes attended
- Total classroom duration

The primary outcome variable was the self-reported
number of nonacademic smartphone checks during the
participant's most recent day of classes.

## 6. Data Processing

The data cleaning stage performs the following operations:

1. Import the original survey dataset.
2. Remove the identified test submission.
3. Standardize categorical responses.
4. Filter ineligible respondents.
5. Convert numerical variables.
6. Validate numerical and categorical values.
7. Identify matching response patterns.
8. Remove timestamps.
9. Assign sequential participant identifiers.
10. Export the cleaned dataset.

Matching responses are flagged for review rather than
automatically removed, since identical answers do not
necessarily establish duplicate submissions.

### Data Processing Summary

| Processing Stage | Records |
|---|---:|
| Original survey responses | 50 |
| Test submission removed | 1 |
| Ineligible responses excluded | 5 |
| Eligible responses retained | 44 |
| Laptop users | 26 |
| Non-laptop users | 18 |
| Data retention rate | 88% |

## 7. Sampling Methodology

Random sampling without replacement was performed
separately within each laptop usage group.

Fixed random seeds were used to ensure computational
reproducibility.

| Group | Available | Selected | Random Seed |
|---|---:|---:|---:|
| Laptop Users | 26 | 15 | 42 |
| Non-Laptop Users | 18 | 15 | 43 |
| Total | 44 | 30 | — |

The final analytical sample consisted of 30 observations.

Random selection was limited to the voluntary respondent
pool and does not constitute random sampling from the
general college student population.

## 8. Research Variables

| Variable | Classification |
|---|---|
| Laptop usage | Categorical grouping variable |
| Nonacademic phone checks | Quantitative discrete outcome |
| College student eligibility | Categorical screening variable |
| Number of classes | Quantitative discrete variable |
| Total classroom minutes | Quantitative duration variable |

Class count and classroom duration were collected but
were not controlled for in the primary hypothesis test.

## 9. Descriptive Statistical Analysis

The following statistical measures were calculated
for each analytical group:

- Sample size
- Mean
- Median
- Mode
- Sample variance
- Sample standard deviation
- Minimum and maximum
- Range
- First and third quartiles
- Interquartile range
- Standard error
- Margin of error
- 90% confidence intervals
- Outlier counts

Outliers were identified using the 1.5 × IQR method.

Confidence intervals were calculated using Student's
t-distribution and sample standard deviations.

## 10. Hypothesis Testing

A pooled independent two-sample t-test was selected
to maintain consistency with the original academic
research methodology.

### Null Hypothesis (H0)

The population mean number of nonacademic smartphone
checks is equal between laptop and non-laptop users.

### Alternative Hypothesis (Ha)

The population mean number of nonacademic smartphone
checks differs between laptop and non-laptop users.

### Test Configuration

| Parameter | Specification |
|---|---|
| Statistical test | Independent two-sample t-test |
| Variance assumption | Equal population variances |
| Test direction | Two-tailed |
| Significance level | 0.05 |
| Laptop sample size | 15 |
| Non-laptop sample size | 15 |
| Degrees of freedom | 28 |

The formula-based t-statistic was independently
cross-validated against SciPy's statistical
implementation.

## 11. Statistical Assumption Assessment

The following diagnostic methods were implemented:

| Assumption or Property | Assessment Method |
|---|---|
| Normality | Shapiro-Wilk test |
| Variance equality | Median-centered Levene's test |
| Distribution asymmetry | Sample skewness |
| Outliers | Interquartile range method |
| Independence | Research design assessment |

The laptop group demonstrated a departure from normality.

Failure to reject the equal-variance hypothesis does
not establish that population variances are identical.

Statistical diagnostics cannot independently establish
participant independence or response authenticity.

## 12. Data Visualization

Five statistical visualizations were developed:

1. Mean comparison with 90% confidence intervals
2. Comparative boxplots
3. Frequency distribution histograms
4. Individual observation plots
5. Hypothesis test distribution and rejection regions

Visualizations were generated using Matplotlib and
Seaborn and exported as 300 DPI PNG files.

## 13. Computational Reproducibility

The analytical workflow was organized into five
independent Python processing stages:

```mermaid
flowchart TD
    A[Survey Data] --> B[Data Cleaning]
    B --> C[Random Sampling]
    C --> D[Descriptive Statistics]
    D --> E[Hypothesis Testing]
    E --> F[Data Visualization]
    F --> G[Analytical Outputs]
```

The complete workflow is orchestrated through
`run_pipeline.py`.

Fixed random seeds, pinned dependencies, structured
validation, and SHA-256 output comparisons support
computational reproducibility.

## 14. Research Limitations

The research is subject to the following limitations:

- Small analytical sample size.
- Voluntary response sampling.
- Self-reported smartphone activity.
- Potential response and selection biases.
- Differences in classroom duration and class count.
- Departure from normality in the laptop group.
- Unresolved concerns regarding response provenance.
- Limited generalizability to broader populations.

Some response patterns resembled previously generated
practice examples. Their authenticity could not be
independently established.

Consequently, the statistical results should be
interpreted as exploratory rather than validated
population-level findings.

## 15. Data Privacy and Research Integrity

Original survey records and participant-level
processed datasets are intended to remain private.

Public distribution of research outputs is subject
to appropriate privacy and data-sharing review.

Computational reproducibility demonstrates consistency
of the analytical workflow but does not establish
the authenticity of the underlying observations.

## 16. Software and Tools

- Python 3.10.11
- Pandas
- NumPy
- SciPy
- Matplotlib
- Seaborn
- Visual Studio Code
- Google Forms

---

**Author:** Aayush Udas

**Project:** Digital Behavior Analytics

**Academic Origin:** MA235 Final Research Project,
Fall 2026
