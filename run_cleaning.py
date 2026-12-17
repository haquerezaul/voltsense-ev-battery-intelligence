
from src.data_cleaning import clean_capacity_dataset

INPUT_PATH = "data/processed/reference_capacity.csv"

OUTPUT_PATH = (
    "data/processed/clean_capacity_dataset.csv"
)

clean_df = clean_capacity_dataset(
    INPUT_PATH,
    OUTPUT_PATH
)
