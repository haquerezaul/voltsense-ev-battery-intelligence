
import pandas as pd


def create_features(input_path, output_path):

    df = pd.read_csv(input_path)

    # Ensure records are in chronological test order
    df = df.sort_values(
        ["battery_id", "test_number"]
    ).copy()

    # Create features separately for each battery
    grouped = df.groupby("battery_id", group_keys=False)

    # Sequence number among retained tests
    df["test_index"] = grouped.cumcount() + 1

    # Capacity from the previous test
    df["previous_capacity_ah"] = (
        grouped["capacity_ah"].shift(1)
    )

    # Change between the current and previous test
    df["capacity_change_ah"] = (
        df["capacity_ah"] - df["previous_capacity_ah"]
    )

    # Percentage change from the previous test
    df["capacity_change_percent"] = (
        df["capacity_change_ah"]
        / df["previous_capacity_ah"]
    ) * 100

    # Average capacity across the current and previous
    # two retained tests. No future values are included.
    df["rolling_capacity_mean_3"] = (
        df.groupby("battery_id")["capacity_ah"]
        .transform(
            lambda series: series.rolling(
                window=3,
                min_periods=1
            ).mean()
        )
    )

    # Target: capacity at the next reference test
    df["next_capacity_ah"] = (
        grouped["capacity_ah"].shift(-1)
    )

    # Remove rows without the historical information
    # or next-test target required for training
    features_df = df.dropna(
        subset=[
            "previous_capacity_ah",
            "capacity_change_ah",
            "capacity_change_percent",
            "next_capacity_ah"
        ]
    ).copy()

    features_df.to_csv(output_path, index=False)

    print("\n========== FEATURE ENGINEERING SUMMARY ==========")
    print("Original clean records:", len(df))
    print("Feature records:", len(features_df))
    print("Unique batteries:", features_df["battery_id"].nunique())

    print("\nGenerated features:")
    print([
        "test_index",
        "capacity_ah",
        "previous_capacity_ah",
        "capacity_change_ah",
        "capacity_change_percent",
        "rolling_capacity_mean_3",
        "average_current_a",
        "duration_seconds"
    ])

    print("\nSample feature records:")
    print(
        features_df[
            [
                "battery_id",
                "test_index",
                "capacity_ah",
                "previous_capacity_ah",
                "capacity_change_ah",
                "rolling_capacity_mean_3",
                "next_capacity_ah"
            ]
        ].head(10).to_string(index=False)
    )

    print("\nSaved to:", output_path)

    return features_df
