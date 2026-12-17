
import csv
import io
from zipfile import ZipFile

ZIP_PATH = "data/raw/battery_alt_dataset.zip"

CSV_PATH = (
    "battery_alt_dataset/"
    "regular_alt_batteries/battery10.csv"
)

with ZipFile(ZIP_PATH, "r") as archive:

    with archive.open(CSV_PATH) as file:

        text_file = io.TextIOWrapper(
            file,
            encoding="utf-8-sig"
        )

        reader = csv.DictReader(text_file)

        active_segment = []
        segment_number = 0

        for row_number, row in enumerate(reader, start=1):

            is_reference = (
                row["mode"] == "-1.0"
                and row["mission_type"] == "0.0"
            )

            if is_reference:
                active_segment.append(row)

            else:
                if len(active_segment) >= 2:

                    segment_number += 1

                    if len(active_segment) <= 10:

                        print("\nSEGMENT:", segment_number)
                        print(
                            "Rows:",
                            len(active_segment)
                        )

                        print("\nPrevious rows:")

                        for item in active_segment[:3]:
                            print(
                                item["time"],
                                item["mode"],
                                item["mission_type"],
                                item["current_load"]
                            )

                        print("\nFollowing row:")
                        print(
                            row["time"],
                            row["mode"],
                            row["mission_type"],
                            row["current_load"]
                        )

                active_segment = []
