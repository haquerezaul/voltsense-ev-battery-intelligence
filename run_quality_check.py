
import pandas as pd

DATA_PATH = "data/processed/reference_capacity.csv"

df = pd.read_csv(DATA_PATH)

print("\n========== 15 LOWEST CAPACITY RECORDS ==========")

lowest = df.nsmallest(15, "capacity_ah")

print(
    lowest[
        [
            "battery_id",
            "test_number",
            "capacity_ah",
            "duration_seconds",
            "observations"
        ]
    ].to_string(index=False)
)


print("\n========== OBSERVATION COUNT DISTRIBUTION ==========")

print(
    df["observations"].describe()
)


print("\n========== VERY SHORT SEGMENTS ==========")

short_segments = df[
    (df["capacity_ah"] < 0.1)
]

print("Suspicious records:", len(short_segments))

print(
    short_segments[
        [
            "battery_id",
            "test_number",
            "capacity_ah",
            "duration_seconds",
            "observations"
        ]
    ].to_string(index=False)
)
