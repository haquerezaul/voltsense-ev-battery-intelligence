
import pandas as pd

DATA_PATH = "data/processed/reference_capacity.csv"

df = pd.read_csv(DATA_PATH)

print("\n========== AVERAGE CURRENT ANALYSIS ==========")

print(
    df["average_current_a"].describe().round(4)
)

print("\n========== CURRENT BY BATTERY ==========")

summary = (
    df.groupby("battery_id")
    .agg(
        total_segments=("capacity_ah", "count"),
        average_current=("average_current_a", "mean"),
        minimum_current=("average_current_a", "min"),
        maximum_current=("average_current_a", "max")
    )
    .round(4)
)

print(summary.to_string())

print("\n========== SEGMENTS FAR FROM 2.5 A ==========")

unusual = df[
    (df["average_current_a"] < 2.0)
    | (df["average_current_a"] > 3.0)
]

print("Segments to investigate:", len(unusual))

print(
    unusual[
        [
            "battery_id",
            "test_number",
            "capacity_ah",
            "observations",
            "average_current_a"
        ]
    ].to_string(index=False)
)
