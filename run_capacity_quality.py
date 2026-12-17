
import pandas as pd

DATA_PATH = "data/processed/reference_capacity.csv"

df = pd.read_csv(DATA_PATH)

# Separate short fragments from longer segments.
# This is an investigation split, not a final cleaning rule.

short_segments = df[
    df["duration_seconds"] < 5
]

long_segments = df[
    df["duration_seconds"] >= 5
].copy()


print("\n========== CAPACITY QUALITY CHECK ==========")

print("Total segments:", len(df))
print("Short fragments:", len(short_segments))
print("Longer segments:", len(long_segments))


print("\n========== LONGER SEGMENT CAPACITY ==========")

print(
    long_segments["capacity_ah"]
    .describe()
    .round(4)
)


print("\n========== LONGER SEGMENT CURRENT ==========")

print(
    long_segments["average_current_a"]
    .describe()
    .round(4)
)


print("\n========== LOWEST 15 CAPACITIES ==========")

print(
    long_segments.nsmallest(15, "capacity_ah")[
        [
            "battery_id",
            "test_number",
            "capacity_ah",
            "duration_seconds",
            "observations",
            "average_current_a"
        ]
    ].to_string(index=False)
)


print("\n========== HIGHEST 15 CAPACITIES ==========")

print(
    long_segments.nlargest(15, "capacity_ah")[
        [
            "battery_id",
            "test_number",
            "capacity_ah",
            "duration_seconds",
            "observations",
            "average_current_a"
        ]
    ].to_string(index=False)
)
