
# Pristyn Care Health – Patient Funnel Analysis

## Project Overview
This project focuses on analysing the elective surgery patient journey and identifying opportunities to improve patient conversion.

The planned patient funnel consists of seven stages:

1. Ad Click
2. Enquiry
3. Consultation
4. Diagnostics
5. Booking
6. Surgery
7. Follow-up
 
## Project Objectives
- Analyse patient journey conversion rates.
- Identify major patient drop-off points.
- Study patient satisfaction and operational performance.
- Identify data quality issues.
- Estimate the potential revenue impact of a 5% conversion improvement.
- Recommend A/B testing opportunities.

## Datasets
Three datasets were provided:

| Dataset | Records |
|---|---:|
| Healthcare Appointments | 2,000 |
| Patient Satisfaction | 600 |
| Resource Utilisation | 400 |

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook
- VS Code
- CSV

## Project Structure

```text
pristyn-care-health/
│
├── data/
├── notebooks/
├── scripts/
│   ├── data_pipeline.py
│   └── funnel_data_gaps.py
│
├── outputs/
│   ├── documents/
│   ├── appointments_clean.csv
│   ├── satisfaction_clean.csv
│   ├── resource_clean.csv
│   ├── baseline_metrics_report.csv
│   ├── data_quality_summary.csv
│   ├── data_quality_issue_log.csv
│   └── patient_funnel_data_gaps.csv
│
└── README.md
```

## Completed Work
- Dataset inspection and validation.
- Missing-value handling.
- Date conversion and validation.
- Business-rule validation.
- Baseline metrics calculation.
- Data quality documentation.
- Python data pipeline development.
- Cleaned dataset generation.
- Patient funnel data availability assessment.
- Funnel data gap report.
- Stakeholder data request document.

## Key Baseline Findings

- Total appointments: 2,000
- No-show appointments: 324
- No-show rate: 16.20%
- Average waiting time: 35.23 minutes
- Overall patient satisfaction: 3.04/5
- Recommendation Yes rate: 58.50%

## Data Quality Findings

Resource Utilisation dataset:
- Bed capacity issues: 175 records
- ICU capacity issues: 175 records
- Surgery count inconsistencies: 182 records

These records have been flagged for stakeholder clarification rather than automatically corrected.

## Important Data Limitation

The available datasets do not contain complete event-level records for all seven patient funnel stages.

Additional stakeholder data is required before calculating valid end-to-end conversion rates, statistically significant leakage points, and revenue uplift.

## Project Status

Data inspection, cleaning, baseline reporting, pipeline development and initial funnel data gap assessment have been completed.

Further funnel analysis depends on receiving the required stakeholder data.
