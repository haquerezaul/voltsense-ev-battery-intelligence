
import pandas as pd

DATA_PATH = "data/processed/reference_capacity.csv"

df = pd.read_csv(DATA_PATH)

# Get all records belonging to battery36
battery = df[
    df["battery_id"] == "battery36"
].sort_values("test_number").copy()

print("\n========== BATTERY36 INFORMATION ==========")

print("Battery ID:", "battery36")
print("Dataset group:", battery["battery_group"].iloc[0])
print("Total extracted segments:", len(battery))

print("\n========== COMPLETE CAPACITY HISTORY ==========")

print(
    battery[
        [
            "test_number",
            "capacity_ah",
            "duration_seconds",
            "observations",
            "average_current_a"
        ]
    ].round(4).to_string(index=False)
)

# Exclude tiny fragments for this descriptive comparison.
valid_duration = battery[
    battery["duration_seconds"] >= 5
]

print("\n========== FIRST VS LAST LONG SEGMENT ==========")

first_capacity = valid_duration.iloc[0]["capacity_ah"]
last_capacity = valid_duration.iloc[-1]["capacity_ah"]

change = (
    (last_capacity - first_capacity)
    / first_capacity
) * 100

print("First capacity:", round(first_capacity, 4), "Ah")
print("Last capacity:", round(last_capacity, 4), "Ah")
print("Percentage change:", round(change, 2), "%")

print("\n========== CAPACITY TREND ==========")

print(
    "Capacity generally decreases as test number increases."
    if valid_duration["capacity_ah"].corr(
        valid_duration["test_number"]
    ) < 0
    else "Capacity does not show a simple decreasing trend."
)
