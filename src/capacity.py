
import csv
import io
from zipfile import ZipFile


def calculate_discharge_capacity(rows):
    """
    Calculate discharged capacity using current and time.

    Returns capacity in Ampere-hours (Ah).
    """

    capacity_ah = 0.0

    for i in range(1, len(rows)):
        previous_time, previous_current = rows[i - 1]
        current_time, current_current = rows[i]

        time_difference = current_time - previous_time

        if time_difference <= 0:
            continue

        average_current = (
            abs(previous_current) + abs(current_current)
        ) / 2

        capacity_ah += (
            average_current * time_difference / 3600
        )

    return capacity_ah


def create_segment_record(active_segment):
    """
    Calculate and return details of one detected segment.
    """

    capacity = calculate_discharge_capacity(active_segment)

    duration = (
        active_segment[-1][0] - active_segment[0][0]
    )

    average_current = (
        sum(abs(current) for _, current in active_segment)
        / len(active_segment)
    )

    return {
        "capacity_ah": capacity,
        "duration_seconds": duration,
        "observations": len(active_segment),
        "average_current_a": average_current
    }


def extract_reference_discharge_segments(
    zip_path,
    csv_path
):
    """
    Extract reference discharge segments from a battery CSV
    stored inside a ZIP archive.
    """

    segments = []
    active_segment = []

    with ZipFile(zip_path, "r") as archive:

        with archive.open(csv_path) as file:

            text_file = io.TextIOWrapper(
                file,
                encoding="utf-8-sig"
            )

            reader = csv.DictReader(text_file)

            for row in reader:

                is_reference_discharge = (
                    row["mode"] == "-1.0"
                    and row["mission_type"] == "0.0"
                )

                if is_reference_discharge:

                    try:
                        time = float(row["time"])
                        current = float(row["current_load"])

                        active_segment.append(
                            (time, current)
                        )

                    except (ValueError, TypeError):

                        # Invalid observation ends the current segment.
                        if len(active_segment) >= 2:
                            segments.append(
                                create_segment_record(active_segment)
                            )

                        active_segment = []

                else:

                    if len(active_segment) >= 2:
                        segments.append(
                            create_segment_record(active_segment)
                        )

                    active_segment = []

            # Save the final segment if the file ends during discharge.
            if len(active_segment) >= 2:
                segments.append(
                    create_segment_record(active_segment)
                )

    return segments
