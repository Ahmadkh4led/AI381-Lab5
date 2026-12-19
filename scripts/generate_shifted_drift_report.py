from pathlib import Path

import pandas as pd
from evidently import Report
from evidently.presets import DataDriftPreset

reference = pd.read_csv("data/churn_v1.csv")
current = pd.read_csv("data/churn_v2_shifted.csv")

current = current.rename(columns={"monthly_fee": "monthly_charges"})

features = [
    "tenure_months",
    "monthly_charges",
    "contract",
    "internet_service",
    "support_calls",
]

report = Report([DataDriftPreset()])
snapshot = report.run(
    reference_data=reference[features],
    current_data=current[features],
)

output = Path("monitoring/drift_report.html")
snapshot.save_html(str(output))

print(f"Shifted drift report saved to: {output}")
print(f"Reference rows: {len(reference)}")
print(f"Shifted rows: {len(current)}")
