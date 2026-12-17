
import pandas as pd

DATA_PATH = "data/processed/reference_capacity.csv"

df = pd.read_csv(DATA_PATH)

# Exclude very short fragments for this exploratory analysis.
# The 5-second cutoff is only an investigation filter,
# not yet a scientifically approved cleaning rule.

df = df[
    df["duration_seconds"] >= 5
].copy()

df = df.sort_values(
    ["battery_id", "test_number"]
)

results = []

for battery_id, battery in df.groupby("battery_id"):

    battery = battery.sort_values("test_number")

    first_capacity = battery.iloc[0]["capacity_ah"]
    last_capacity = battery.iloc[-1]["capacity_ah"]

    percentage_change = (
        (last_capacity - first_capacity)
        / first_capacity
    ) * 100

    correlation = battery[
        "test_number"
    ].corr(
        battery["capacity_ah"]
    )

    results.append({
        "battery_id": battery_id,
        "battery_group": battery.iloc[0]["battery_group"],
        "tests": len(battery),
        "first_capacity": first_capacity,
        "last_capacity": last_capacity,
        "change_percent": percentage_change,
        "trend_correlation": correlation
    })


summary = pd.DataFrame(results)

summary = summary.sort_values(
    "change_percent"
)

print("\n========== BATTERY DEGRADATION OVERVIEW ==========")

print(
    summary.round(4).to_string(
        index=False,
        formatters={
            "change_percent": "{:.2f}%".format,
            "trend_correlation": "{:.4f}".format
        }
    )
)

print("\n========== BATTERY GROUP SUMMARY ==========")

group_summary = (
    summary.groupby("battery_group")["change_percent"]
    .agg(
        battery_count="count",
        average_change="mean",
        minimum_change="min",
        maximum_change="max"
    )
)

print(
    group_summary.round(2).to_string()
)