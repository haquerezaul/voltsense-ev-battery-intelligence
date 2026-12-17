
import pandas as pd


def analyze_capacity_dataset(file_path):

    df = pd.read_csv(file_path)

    print("\n========== DATASET OVERVIEW ==========")

    print("Total records:", len(df))
    print("Unique batteries:", df["battery_id"].nunique())
    print("Battery groups:")
    print(df["battery_group"].value_counts())

    print("\n========== CAPACITY STATISTICS ==========")

    print(
        df["capacity_ah"].describe()
    )

    print("\n========== BATTERY-WISE CAPACITY ==========")

    summary = (
        df.groupby("battery_id")
        .agg(
            total_tests=("test_number", "count"),
            minimum_capacity=("capacity_ah", "min"),
            maximum_capacity=("capacity_ah", "max"),
            average_capacity=("capacity_ah", "mean")
        )
        .round(4)
    )

    print(summary.to_string())

    return df, summary
