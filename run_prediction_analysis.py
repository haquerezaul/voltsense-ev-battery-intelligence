
import pandas as pd

df = pd.read_csv(
    "reports/test_predictions.csv"
)

print("\n========== PREDICTION ANALYSIS ==========")

print(df.head(10).to_string(index=False))

print("\n========== ERROR SUMMARY ==========")

print(
    df["absolute_error_ah"].describe()
)

print("\n========== BATTERY-WISE ERROR ==========")

battery_errors = (
    df.groupby("battery_id")
    ["absolute_error_ah"]
    .mean()
    .sort_values()
)

print(battery_errors)
