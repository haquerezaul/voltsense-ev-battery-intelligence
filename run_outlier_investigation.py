
import pandas as pd

# Load prediction results
predictions = pd.read_csv(
    "reports/test_predictions.csv"
)

# Load feature dataset
features = pd.read_csv(
    "data/processed/features_dataset.csv"
)

# Find Battery22 predictions
battery22 = predictions[
    predictions["battery_id"] == "battery22"
].copy()

# Sort by original test number
battery22 = battery22.sort_values("test_number")

print("\n========== BATTERY22 PREDICTIONS ==========")

print(
    battery22[
        [
            "test_number",
            "actual_capacity_ah",
            "predicted_capacity_ah",
            "absolute_error_ah"
        ]
    ].to_string(index=False)
)

# Identify the largest prediction error
worst = battery22.loc[
    battery22["absolute_error_ah"].idxmax()
]

print("\n========== WORST PREDICTION ==========")
print(worst.to_string())

# Inspect the features used for that prediction
details = features[
    (features["battery_id"] == "battery22") &
    (features["test_number"] == worst["test_number"])
]

print("\n========== FEATURES USED ==========")

print(
    details[
        [
            "test_index",
            "capacity_ah",
            "previous_capacity_ah",
            "capacity_change_ah",
            "capacity_change_percent",
            "rolling_capacity_mean_3",
            "average_current_a",
            "duration_seconds",
            "next_capacity_ah"
        ]
    ].to_string(index=False)
)
