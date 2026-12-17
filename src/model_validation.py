
import pandas as pd

from sklearn.model_selection import GroupKFold, cross_validate
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor
)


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


def validate_models(input_path):

    df = pd.read_csv(input_path)

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]
    groups = df["battery_id"]

    models = {
        "Linear Regression": LinearRegression(),

        "Random Forest": RandomForestRegressor(
            n_estimators=200,
            max_depth=8,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        ),

        "Gradient Boosting": GradientBoostingRegressor(
            n_estimators=150,
            learning_rate=0.05,
            max_depth=2,
            random_state=42
        )
    }

    cv = GroupKFold(n_splits=5)

    results = []

    for name, model in models.items():

        scores = cross_validate(
            model,
            X,
            y,
            groups=groups,
            cv=cv,
            scoring="neg_mean_absolute_error",
            n_jobs=-1
        )

        mae_scores = -scores["test_score"]

        results.append({
            "model": name,
            "average_mae": mae_scores.mean(),
            "mae_std": mae_scores.std()
        })

    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(
        "average_mae"
    )

    print("\n========== GROUP CROSS VALIDATION ==========")

    print(
        results_df.to_string(
            index=False,
            formatters={
                "average_mae": "{:.6f}".format,
                "mae_std": "{:.6f}".format
            }
        )
    )

    results_df.to_csv(
        "reports/cross_validation_results.csv",
        index=False
    )

    print("\nSaved: reports/cross_validation_results.csv")

    return results_df


if __name__ == "__main__":

    validate_models(
        "data/processed/features_dataset.csv"
    )
