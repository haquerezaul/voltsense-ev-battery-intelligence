
from src.capacity import extract_reference_discharge_segments

ZIP_PATH = "data/raw/battery_alt_dataset.zip"

CSV_PATH = (
    "battery_alt_dataset/"
    "regular_alt_batteries/battery00.csv"
)

segments = extract_reference_discharge_segments(
    ZIP_PATH,
    CSV_PATH
)

print("\nVOLT SENSE - BATTERY CAPACITY ANALYSIS")

for index, segment in enumerate(segments, start=1):

    print(
        f"Test {index}: "
        f"{segment['capacity_ah']:.4f} Ah | "
        f"{segment['duration_seconds']:.2f} sec | "
        f"{segment['observations']} observations"
    )

print(f"\nTotal reference tests: {len(segments)}")
