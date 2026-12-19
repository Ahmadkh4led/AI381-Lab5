import pandas as pd

df = pd.read_csv("data/churn_v2.csv")

# Deliberate synthetic shifts for drift testing.
df["monthly_fee"] = (df["monthly_fee"] + 15).clip(upper=130)
df["support_calls"] = (df["support_calls"] + 2).clip(upper=8)

# Increase the proportion of fiber customers.
df["internet_service"] = "fiber"
df.loc[df.index[::3], "internet_service"] = "dsl"

output = "data/churn_v2_shifted.csv"
df.to_csv(output, index=False)

print(f"Created: {output}")
print(f"Rows: {len(df)}")
print("Applied shifts: monthly_fee +15 (capped at 130),")
print("support_calls +2 (capped at 8), and changed service distribution.")
