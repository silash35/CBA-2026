import csv
import os

import numpy as np

BENCHMARK_FIELDNAMES = [
    "run",
    "t",
    "request_duration",
    "optimization_status",
    "objective_func_calls",
]


def add_noise(
    h_values: list[float], noise_intensity: float, rng: np.random.Generator
) -> list[float]:
    h = np.array(h_values)
    noise = rng.normal(loc=0.0, scale=noise_intensity, size=2)
    return (h + noise).tolist()


def push_benchmark(data: dict, filename: str) -> None:
    file_exists = os.path.exists(filename)

    with open(filename, mode="a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=BENCHMARK_FIELDNAMES)
        if not file_exists:
            writer.writeheader()
        writer.writerow(data)
