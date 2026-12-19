from pathlib import Path

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

# Load datasets
reference = pd.read_csv("data/churn_v1.csv")
current = pd.read_csv("data/churn_v2.csv")

# Normalize column names
current = current.rename(columns={"monthly_fee": "monthly_charges"})

# Compare input features only
features = [
    "tenure_months",
    "monthly_charges",
    "contract",
    "internet_service",
    "support_calls",
]

reference = reference[features].copy()
current = current[features].copy()

# Generate Evidently data drift report
report = Report([
    DataDriftPreset(),
])

snapshot = report.run(
    reference_data=reference,
    current_data=current,
)

# Save HTML report
output = Path("monitoring/drift_report.html")
output.parent.mkdir(parents=True, exist_ok=True)
snapshot.save_html(str(output))

print(f"Drift report saved to: {output}")
print(f"Reference rows: {len(reference)}")
print(f"Current rows: {len(current)}")
print("Compared features:", ", ".join(features))
