
import csv
from pathlib import PurePosixPath
from zipfile import ZipFile

from src.capacity import extract_reference_discharge_segments


def process_all_batteries(zip_path, output_path):
    """
    Process every battery CSV inside the dataset ZIP.

    Extract reference discharge segments and calculate
    their capacity and average current.
    """

    all_results = []

    with ZipFile(zip_path, "r") as archive:

        csv_files = [
            name for name in archive.namelist()
            if name.lower().endswith(".csv")
            and not name.startswith("__MACOSX/")
        ]

        csv_files.sort()

        print(f"Found {len(csv_files)} CSV files.")

        for file_number, csv_path in enumerate(
            csv_files, start=1
        ):

            path = PurePosixPath(csv_path)

            battery_id = path.stem
            battery_group = path.parent.name

            print(
                f"\nProcessing {file_number}/{len(csv_files)}: "
                f"{battery_id}"
            )

            segments = extract_reference_discharge_segments(
                zip_path,
                csv_path
            )

            for test_number, segment in enumerate(
                segments, start=1
            ):

                all_results.append({
                    "battery_id": battery_id,
                    "battery_group": battery_group,
                    "test_number": test_number,
                    "capacity_ah": segment["capacity_ah"],
                    "duration_seconds": segment["duration_seconds"],
                    "observations": segment["observations"],
                    "average_current_a": segment["average_current_a"],
                    "source_file": csv_path
                })

            print(
                f"Reference tests found: {len(segments)}"
            )

    fieldnames = [
        "battery_id",
        "battery_group",
        "test_number",
        "capacity_ah",
        "duration_seconds",
        "observations",
        "average_current_a",
        "source_file"
    ]

    with open(output_path, "w", newline="") as output_file:

        writer = csv.DictWriter(
            output_file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(all_results)

    print("\n========== PROCESSING SUMMARY ==========")
    print(f"CSV files processed: {len(csv_files)}")
    print(f"Reference tests found: {len(all_results)}")
    print(f"Output saved to: {output_path}")

    return all_results
