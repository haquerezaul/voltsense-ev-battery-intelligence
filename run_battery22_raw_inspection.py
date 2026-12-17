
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


print("Total reference tests:", len(reference_tests))

# Select test 22 and test 23
for test_number in [22, 23]:

    rows = reference_tests[test_number - 1]

    times = [float(r["time"]) for r in rows]
    currents = [float(r["current_load"]) for r in rows]

    voltages = [
        float(r["voltage_load"])
        for r in rows
        if r["voltage_load"].strip()
    ]

    print(f"\n========== TEST {test_number} ==========")

    print("Observations:", len(rows))
    print("Duration:", round(times[-1] - times[0], 3), "seconds")

    print(
        "Average current:",
        round(sum(abs(c) for c in currents) / len(currents), 4),
        "A"
    )

    print("First load voltage:", voltages[0], "V")
    print("Last load voltage:", voltages[-1], "V")
    print("Minimum load voltage:", min(voltages), "V")
    print("Maximum load voltage:", max(voltages), "V")
