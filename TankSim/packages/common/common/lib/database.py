import csv
import os

from common.types.data import Data

data_filename = "output/data.csv"

# Delete previous data
if os.path.exists(data_filename):
    os.remove(data_filename)


def push(data: Data):
    with open(data_filename, mode="a", newline="", encoding="utf-8") as csv_file:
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
        ]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        if csv_file.tell() == 0:
            writer.writeheader()

        writer.writerow(data)
