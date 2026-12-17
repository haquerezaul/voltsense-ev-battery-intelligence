
from src.feature_engineering import create_features

INPUT_PATH = (
    "data/processed/clean_capacity_dataset.csv"
)

OUTPUT_PATH = (
    "data/processed/features_dataset.csv"
)

features_df = create_features(
    INPUT_PATH,
    OUTPUT_PATH
)
