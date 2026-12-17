
from pathlib import Path
import joblib
import pandas as pd

from sklearn.linear_model import LinearRegression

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

PREVIOUS_TEST_BATTERIES = [
    "battery00",
    "battery22",
    "battery25",
    "battery36",
    "battery41"
]


def train_final_model(input_path):

    df = pd.read_csv(input_path)

    # Exclude batteries used in earlier model selection
    train_df = df[
        ~df["battery_id"].isin(PREVIOUS_TEST_BATTERIES)
    ].copy()

    X = train_df[FEATURE_COLUMNS]
    y = train_df[TARGET_COLUMN]

    model = LinearRegression()
    model.fit(X, y)

    Path("models").mkdir(exist_ok=True)

    joblib.dump(
        {
            "model": model,
            "feature_columns": FEATURE_COLUMNS
        },
        "models/final_model.joblib"
    )

    print("========== FINAL MODEL TRAINED ==========")
    print("Training records:", len(train_df))
    print("Training batteries:", train_df["battery_id"].nunique())
    print("Excluded batteries:", PREVIOUS_TEST_BATTERIES)
    print("Model: Linear Regression")
    print("Saved: models/final_model.joblib")

    return model


if __name__ == "__main__":
    train_final_model(
        "data/processed/features_dataset.csv"
    )
