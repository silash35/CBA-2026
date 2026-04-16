import csv
import os

from common.types.data import Data

default_filename = "output/data.csv"


def push(data: Data, filename: str = default_filename) -> None:
    # Delete previous data
    if os.path.exists(filename) and data["t"] == 0.0:
        os.remove(filename)

    with open(filename, mode="a", newline="", encoding="utf-8") as csv_file:
        fieldnames = [
            "t",
            # User inputs
            "sp",
            "h1_switch",
            "h2_switch",
            # Simulated sensors
            "h1_sensor",
            "h2_sensor",
            # API response
            "q",
            "h1_API",
            "h2_API",
            "request_duration",
            "optimization_status",
            "objective_func_calls",
        ]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        if csv_file.tell() == 0:
            writer.writeheader()

        writer.writerow(data)
