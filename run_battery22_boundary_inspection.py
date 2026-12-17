
import csv
import io
from zipfile import ZipFile

ZIP_PATH = "data/raw/battery_alt_dataset.zip"

CSV_PATH = (
    "battery_alt_dataset/regular_alt_batteries/battery22.csv"
)

with ZipFile(ZIP_PATH, "r") as archive:

    with archive.open(CSV_PATH) as file:

        text_file = io.TextIOWrapper(
            file,
            encoding="utf-8-sig"
        )

        reader = csv.DictReader(text_file)

        rows = list(reader)


# Find the beginning and ending positions
# of reference discharge segments.
segments = []
active_indices = []

for index, row in enumerate(rows):

    is_reference = (
        row["mode"] == "-1.0"
        and row["mission_type"] == "0.0"
    )

    if is_reference:
        active_indices.append(index)

    else:
        if len(active_indices) >= 2:
            segments.append(active_indices)

        active_indices = []

if len(active_indices) >= 2:
    segments.append(active_indices)


# Inspect tests 22 and 23
for test_number in [22, 23]:

    segment = segments[test_number - 1]

    start = segment[0]
    end = segment[-1]

    print(f"\n========== TEST {test_number} ==========")

    print("\nLAST 5 ROWS INSIDE DISCHARGE")

    for row in rows[end - 4:end + 1]:
        print(
            "Time:", row["time"],
            "| Mode:", row["mode"],
            "| Mission:", row["mission_type"],
            "| Voltage:", row["voltage_load"],
            "| Current:", row["current_load"]
        )

    print("\nNEXT 10 ROWS AFTER DISCHARGE")

    for row in rows[end + 1:end + 11]:
        print(
            "Time:", row["time"],
            "| Mode:", row["mode"],
            "| Mission:", row["mission_type"],
            "| Voltage:", row["voltage_load"],
            "| Current:", row["current_load"]
        )
