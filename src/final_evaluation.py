
from pathlib import Path

import pandas as pd
import numpy as np

from sklearn.model_selection import GroupShuffleSplit
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


FEATURE_COLUMNS = [
    "test_index",
    "capacity_ah",
    "previous_capacity_ah",
    "capacity_change_ah",
    "capacity_change_percent",
    "rolling_capacity_mean_3",
    "average_current_a",
    "duration_seconds"
]

TARGET_COLUMN = "next_capacity_ah"

# Batteries already used in our earlier model-selection test
PREVIOUS_TEST_BATTERIES = [
    "battery00",
    "battery22",
    "battery25",
    "battery36",
    "battery41"
]


def calculate_metrics(actual, predicted):
    return {
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(mean_squared_error(actual, predicted)),
        "R2": r2_score(actual, predicted)
    }


def final_evaluation(input_path):

    df = pd.read_csv(input_path)

    # Keep only batteries not used in the previous test
    fresh_df = df[
        ~df["battery_id"].isin(PREVIOUS_TEST_BATTERIES)
    ].copy()

    print("Total records:", len(df))
    print("Fresh records:", len(fresh_df))
    print("Fresh batteries:", fresh_df["battery_id"].nunique())

    if fresh_df["battery_id"].nunique() < 2:
        raise ValueError("Not enough fresh batteries for evaluation.")

    X = fresh_df[FEATURE_COLUMNS]
    y = fresh_df[TARGET_COLUMN]
    groups = fresh_df["battery_id"]

    splitter = GroupShuffleSplit(
        n_splits=1,
        test_size=0.25,
        random_state=42
    )

    train_idx, test_idx = next(
        splitter.split(X, y, groups)
    )

    X_train = X.iloc[train_idx]
    X_test = X.iloc[test_idx]

    y_train = y.iloc[train_idx]
    y_test = y.iloc[test_idx]

    print("\nTraining batteries:",
          groups.iloc[train_idx].nunique())

    print("Evaluation batteries:",
          groups.iloc[test_idx].nunique())

    print("Evaluation battery IDs:",
          sorted(groups.iloc[test_idx].unique()))

    # Train Linear Regression
    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    # Persistence baseline: next capacity = current capacity
    baseline_predictions = X_test["capacity_ah"]

    model_metrics = calculate_metrics(
        y_test, predictions
    )

    baseline_metrics = calculate_metrics(
        y_test, baseline_predictions
    )

    results = pd.DataFrame([
        {"model": "Linear Regression", **model_metrics},
        {"model": "Persistence Baseline", **baseline_metrics}
    ])

    print("\n========== FINAL EVALUATION ==========")
    print(results.to_string(index=False, formatters={
        "MAE": "{:.6f}".format,
        "RMSE": "{:.6f}".format,
        "R2": "{:.6f}".format
    }))

    Path("reports").mkdir(exist_ok=True)

    results.to_csv(
        "reports/final_evaluation_results.csv",
        index=False
    )

    prediction_report = pd.DataFrame({
        "battery_id": groups.iloc[test_idx].values,
        "actual_capacity_ah": y_test.values,
        "predicted_capacity_ah": predictions,
        "baseline_capacity_ah": baseline_predictions.values
    })

    prediction_report.to_csv(
        "reports/final_evaluation_predictions.csv",
        index=False
    )

    print("\nSaved final evaluation reports.")

    return results


if __name__ == "__main__":
    final_evaluation(
        "data/processed/features_dataset.csv"
    )
