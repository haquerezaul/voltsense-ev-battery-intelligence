
from src.data_analysis import analyze_capacity_dataset

DATA_PATH = "data/processed/reference_capacity.csv"

df, summary = analyze_capacity_dataset(DATA_PATH)
