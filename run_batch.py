
from src.batch_processor import process_all_batteries

ZIP_PATH = "data/raw/battery_alt_dataset.zip"

OUTPUT_PATH = (
    "data/processed/reference_capacity.csv"
)

results = process_all_batteries(
    ZIP_PATH,
    OUTPUT_PATH
)
