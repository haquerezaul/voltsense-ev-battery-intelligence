
import pandas as pd


def clean_capacity_dataset(input_path, output_path):

    # Load extracted reference discharge records
    df = pd.read_csv(input_path)

    print("Original records:", len(df))

    # Keep only sufficiently long discharge segments.
    # This is a provisional quality filter, not a
    # scientifically validated battery-test definition.
    clean_df = df[
        df["duration_seconds"] >= 5
    ].copy()

    # Remove invalid numerical records
    clean_df = clean_df.dropna(
        subset=[
            "capacity_ah",
            "duration_seconds",
            "average_current_a"
        ]
    )

    # Keep physically meaningful positive values
    clean_df = clean_df[
        (clean_df["capacity_ah"] > 0) &
        (clean_df["duration_seconds"] > 0)
    ]

    # Sort records by battery and test number
    clean_df = clean_df.sort_values(
        ["battery_id", "test_number"]
    )

    clean_df.to_csv(output_path, index=False)

    print("\n========== CLEANING SUMMARY ==========")
    print("Original records:", len(df))
    print("Clean records:", len(clean_df))
    print("Removed records:", len(df) - len(clean_df))
    print("Unique batteries:", clean_df["battery_id"].nunique())

    print("\nBattery group distribution:")
    print(clean_df["battery_group"].value_counts())

    print("\nSaved to:", output_path)

    return clean_df
