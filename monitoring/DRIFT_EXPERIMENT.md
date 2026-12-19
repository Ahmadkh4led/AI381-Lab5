# Data Drift Experiment – AI381 Lab 5

## Objective
Demonstrate data drift detection using Evidently by comparing
reference customer data with a deliberately shifted synthetic dataset.

## Datasets
- Reference: `data/churn_v1.csv` (1,200 rows)
- Original current dataset: `data/churn_v2.csv` (1,500 rows)
- Shifted test dataset: `data/churn_v2_shifted.csv` (1,500 rows)

## Deliberate Changes
A separate synthetic copy of the current dataset was created.
The original datasets were not modified.

- Increased `monthly_fee` by 15, capped at 130.
- Increased `support_calls` by 2, capped at 8.
- Changed `internet_service` distribution to create a clear categorical shift.

The `monthly_fee` column was renamed to `monthly_charges`
to match the reference dataset.

## Evidently Results
- Total analyzed features: 5
- Drifted features: 3
- Share of drifted features: 60%

Detected:
- `support_calls`
- `monthly_charges`
- `internet_service`

Not detected:
- `tenure_months`

## Conclusion
Evidently detected distribution changes in 3 out of 5 analyzed
features (60%) in the deliberately shifted synthetic dataset.

This experiment demonstrates the data drift monitoring workflow.
The shifted dataset is synthetic test data, not real customer data.

## Report
See `monitoring/drift_report.html`.
