
import pandas as pd

DATA_PATH = "data/processed/reference_capacity.csv"

df = pd.read_csv(DATA_PATH)

print("\n========== DATASET OVERVIEW ==========")

print("Total segments:", len(df))
print("Unique batteries:", df["battery_id"].nunique())


# 1. Overall duration statistics

print("\n========== DURATION STATISTICS ==========")

print(
    df["duration_seconds"]
    .describe(
        percentiles=[0.05, 0.10, 0.25, 0.50, 0.75, 0.90, 0.95]
    )
    .round(2)
)


# 2. Count segments by duration ranges

print("\n========== DURATION RANGE ANALYSIS ==========")

ranges = {
    "Below 5 seconds": df["duration_seconds"] < 5,
    "5 to 60 seconds": (
        (df["duration_seconds"] >= 5)
        & (df["duration_seconds"] < 60)
    ),
    "1 to 5 minutes": (
        (df["duration_seconds"] >= 60)
        & (df["duration_seconds"] < 300)
    ),
    "5 to 10 minutes": (
        (df["duration_seconds"] >= 300)
        & (df["duration_seconds"] < 600)
    ),
    "10 to 30 minutes": (
        (df["duration_seconds"] >= 600)
        & (df["duration_seconds"] < 1800)
    ),
    "30 minutes or more": df["duration_seconds"] >= 1800
}

for label, condition in ranges.items():

    count = condition.sum()

    percentage = count / len(df) * 100

    print(
        f"{label}: {count} segments ({percentage:.2f}%)"
    )


# 3. Shortest 20 segments

print("\n========== 20 SHORTEST SEGMENTS ==========")

shortest = df.nsmallest(
    20,
    "duration_seconds"
)

print(
    shortest[
        [
            "battery_id",
            "test_number",
            "duration_seconds",
            "observations",
            "capacity_ah",
            "average_current_a"
        ]
    ].to_string(index=False)
)


# 4. Battery-wise duration summary

print("\n========== BATTERY-WISE DURATION ==========")

summary = (
    df.groupby("battery_id")
    .agg(
        total_segments=("duration_seconds", "count"),
        minimum_duration=("duration_seconds", "min"),
        median_duration=("duration_seconds", "median"),
        maximum_duration=("duration_seconds", "max")
    )
    .round(2)
)

print(summary.to_string())
