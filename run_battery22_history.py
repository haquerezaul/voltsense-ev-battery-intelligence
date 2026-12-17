
import pandas as pd

df = pd.read_csv(
    "data/processed/clean_capacity_dataset.csv"
)

battery = df[
    df["battery_id"] == "battery22"
].copy()

battery = battery.sort_values("test_number")

battery["capacity_change"] = (
    battery["capacity_ah"].diff()
)

battery["capacity_change_percent"] = (
    battery["capacity_ah"].pct_change() * 100
)

print("\n========== BATTERY22 COMPLETE HISTORY ==========")

print(
    battery[
        [
            "test_number",
            "capacity_ah",
            "duration_seconds",
            "average_current_a",
            "observations",
            "capacity_change",
            "capacity_change_percent"
        ]
    ].to_string(index=False)
)

print("\n========== LAST FIVE TESTS ==========")

print(
    battery.tail(5).to_string(index=False)
)
