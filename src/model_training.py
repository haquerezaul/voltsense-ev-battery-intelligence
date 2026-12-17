
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import GroupShuffleSplit
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor
)
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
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


def evaluate_model(name, model, X_train, X_test, y_train, y_test):

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = mean_squared_error(
        y_test, predictions
    ) ** 0.5
    r2 = r2_score(y_test, predictions)

    return {
        "model_name": name,
        "mae": mae,
        "rmse": rmse,
        "r2": r2
    }, model, predictions


def train_models(input_path):

    df = pd.read_csv(input_path)

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]
    groups = df["battery_id"]

    # Keep entire batteries separate between training
    # and testing to evaluate unseen-battery performance.
    splitter = GroupShuffleSplit(
        n_splits=1,
        test_size=0.20,
        random_state=42
    )

    train_indices, test_indices = next(
        splitter.split(X, y, groups=groups)
    )

    X_train = X.iloc[train_indices]
    X_test = X.iloc[test_indices]

    y_train = y.iloc[train_indices]
    y_test = y.iloc[test_indices]

    train_batteries = sorted(
        groups.iloc[train_indices].unique()
    )

    test_batteries = sorted(
        groups.iloc[test_indices].unique()
    )

    print("\n========== DATA SPLIT ==========")
    print("Training records:", len(X_train))
    print("Testing records:", len(X_test))
    print("Training batteries:", len(train_batteries))
    print("Testing batteries:", len(test_batteries))
    print("Test battery IDs:", test_batteries)

    # Simple baseline: predict next capacity equals
    # the current measured capacity.
    baseline_predictions = X_test["capacity_ah"]

    results = [{
        "model_name": "Persistence Baseline",
        "mae": mean_absolute_error(
            y_test, baseline_predictions
        ),
        "rmse": mean_squared_error(
            y_test, baseline_predictions
        ) ** 0.5,
        "r2": r2_score(y_test, baseline_predictions)
    }]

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

    trained_models = {}

    for name, model in models.items():

        result, trained_model, predictions = evaluate_model(
            name,
            model,
            X_train,
            X_test,
            y_train,
            y_test
        )

        results.append(result)
        trained_models[name] = trained_model

    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values("mae")

    print("\n========== MODEL COMPARISON ==========")
    print(
        results_df.to_string(
            index=False,
            formatters={
                "mae": "{:.6f}".format,
                "rmse": "{:.6f}".format,
                "r2": "{:.4f}".format
            }
        )
    )

    # Select the best ML model by test MAE.
    # The baseline is not a trainable ML model.
    ml_results = results_df[
        results_df["model_name"] != "Persistence Baseline"
    ]

    best_model_name = ml_results.iloc[0]["model_name"]
    best_model = trained_models[best_model_name]


    # Generate predictions using the selected model
    best_predictions = best_model.predict(X_test)

    # Get original information for the test records
    test_details = df.iloc[test_indices].copy()

    # Create a prediction report
    prediction_df = pd.DataFrame({
        "battery_id": test_details["battery_id"].values,
        "test_number": test_details["test_number"].values,
        "actual_capacity_ah": y_test.values,
        "predicted_capacity_ah": best_predictions,
    })

    # Calculate prediction errors
    prediction_df["absolute_error_ah"] = (
        prediction_df["actual_capacity_ah"]
        - prediction_df["predicted_capacity_ah"]
    ).abs()

    # Save prediction report
    prediction_df.to_csv(
        "reports/test_predictions.csv",
        index=False
    )

    print(
        "Saved predictions: reports/test_predictions.csv"
    )


    # Save model and evaluation artifacts
    Path("models").mkdir(exist_ok=True)
    Path("reports").mkdir(exist_ok=True)

    joblib.dump(
        best_model,
        "models/best_model.joblib"
    )

    results_df.to_csv(
        "reports/model_comparison.csv",
        index=False
    )

    print("\nBest ML model:", best_model_name)
    print("Saved model: models/best_model.joblib")
    print("Saved metrics: reports/model_comparison.csv")

    return results_df, best_model


if __name__ == "__main__":

    train_models(
        "data/processed/features_dataset.csv"
    )
