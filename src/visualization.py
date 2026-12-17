
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


def create_prediction_visualizations(input_path):

    df = pd.read_csv(input_path)

    # Create output folder
    output_dir = Path("reports/figures")
    output_dir.mkdir(parents=True, exist_ok=True)

    # Calculate signed prediction error
    df["prediction_error"] = (
        df["actual_capacity_ah"]
        - df["predicted_capacity_ah"]
    )

    # ---------------------------------
    # GRAPH 1: ACTUAL VS PREDICTED
    # ---------------------------------

    plt.figure(figsize=(8, 6))

    plt.scatter(
        df["actual_capacity_ah"],
        df["predicted_capacity_ah"],
        alpha=0.7
    )

    # Perfect prediction reference line
    minimum = min(
        df["actual_capacity_ah"].min(),
        df["predicted_capacity_ah"].min()
    )

    maximum = max(
        df["actual_capacity_ah"].max(),
        df["predicted_capacity_ah"].max()
    )

    plt.plot(
        [minimum, maximum],
        [minimum, maximum],
        linestyle="--"
    )

    plt.xlabel("Actual Capacity (Ah)")
    plt.ylabel("Predicted Capacity (Ah)")
    plt.title("Actual vs Predicted Battery Capacity")

    plt.tight_layout()

    plt.savefig(
        output_dir / "actual_vs_predicted.png",
        dpi=300
    )

    plt.close()

    # ---------------------------------
    # GRAPH 2: ERROR DISTRIBUTION
    # ---------------------------------

    plt.figure(figsize=(8, 6))

    plt.hist(
        df["prediction_error"],
        bins=20,
        edgecolor="black"
    )

    plt.axvline(
        0,
        linestyle="--"
    )

    plt.xlabel("Prediction Error (Ah)")
    plt.ylabel("Number of Predictions")
    plt.title("Prediction Error Distribution")

    plt.tight_layout()

    plt.savefig(
        output_dir / "prediction_error_distribution.png",
        dpi=300
    )

    plt.close()

    # ---------------------------------
    # FIND WORST PREDICTIONS
    # ---------------------------------

    worst_predictions = df.sort_values(
        "absolute_error_ah",
        ascending=False
    ).head(10)

    print("\n========== TOP 10 LARGEST ERRORS ==========")

    print(
        worst_predictions[
            [
                "battery_id",
                "test_number",
                "actual_capacity_ah",
                "predicted_capacity_ah",
                "absolute_error_ah"
            ]
        ].to_string(index=False)
    )

    print("\nVisualizations saved successfully!")
    print("Location:", output_dir)


if __name__ == "__main__":

    create_prediction_visualizations(
        "reports/test_predictions.csv"
    )
