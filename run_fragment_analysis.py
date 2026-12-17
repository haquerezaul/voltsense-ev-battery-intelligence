
import pandas as pd

DATA_PATH = "data/processed/reference_capacity.csv"

df = pd.read_csv(DATA_PATH)

fragments = df[
    df["observations"] <= 10
].copy()

print("\n========== SHORT SEGMENTS ==========")

print(
    fragments[
        [
            "battery_id",
            "test_number",
            "capacity_ah",
            "duration_seconds",
            "observations"
        ]
    ].to_string(index=False)
)

print("\n========== SEGMENT DISTRIBUTION ==========")

print(
    "Total fragments:",
    len(fragments)
)

print(
    "Total records:",
    len(df)
)

print(
    "Percentage of fragments:",
    round(len(fragments) / len(df) * 100, 2),
    "%"
)
