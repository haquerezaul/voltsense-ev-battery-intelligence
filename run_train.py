
from src.model_training import train_models

results, best_model = train_models(
    "data/processed/features_dataset.csv"
)
