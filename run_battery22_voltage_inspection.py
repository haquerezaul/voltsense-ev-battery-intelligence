
import csv
import io
from zipfile import ZipFile

ZIP_PATH = "data/raw/battery_alt_dataset.zip"

CSV_PATH = (
    "battery_alt_dataset/regular_alt_batteries/battery22.csv"
)

reference_tests = []
active_test = []

with ZipFile(ZIP_PATH, "r") as archive:

    with archive.open(CSV_PATH) as file:

        text_file = io.TextIOWrapper(
            file,
            encoding="utf-8-sig"
        )

        reader = csv.DictReader(text_file)

        for row in reader:

            is_reference = (
                row["mode"] == "-1.0"
                and row["mission_type"] == "0.0"
            )

            if is_reference:
                active_test.append(row)

            else:
                if len(active_test) >= 2:
                    reference_tests.append(active_test)

                active_test = []

        if len(active_test) >= 2:
            reference_tests.append(active_test)


for test_number in [22, 23]:

    rows = reference_tests[test_number - 1]

    print(f"\n========== TEST {test_number} ==========")

    print("\nFIRST 5 ROWS")

    for row in rows[:5]:
        print(
            "Time:", row["time"],
            "| Voltage:", row["voltage_load"],
            "| Current:", row["current_load"]
        )

    print("\nLAST 10 ROWS")

    for row in rows[-10:]:
        print(
            "Time:", row["time"],
            "| Voltage:", row["voltage_load"],
            "| Current:", row["current_load"]
        )

    valid_rows = [
        row for row in rows
        if row["voltage_load"].strip()
    ]

    minimum_row = min(
        valid_rows,
        key=lambda row: float(row["voltage_load"])
    )

    print("\nMINIMUM VOLTAGE ROW")

    print(minimum_row)

    maximum_row = max(
        valid_rows,
        key=lambda row: float(row["voltage_load"])
    )

    print("\nMAXIMUM VOLTAGE ROW")

    print(maximum_row)
