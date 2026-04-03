import time

import numpy as np
from common.lib.api import NMPC_pirnn, NMPC_scipy
from common.lib.simulator import simulator
from lib.config import get_config
from lib.utils import add_noise, push_benchmark


def run_once(NMPC, t_end: float, run_idx: int) -> list[dict]:
    rng = np.random.default_rng(seed=run_idx)

    h_sim: list[float] = [2.9745, 10.3644]
    h_sensor: list[float] = h_sim[:]
    t: float = 0.0
    records = []

    while True:
        if t_end is not None and t >= t_end:
            break

        cfg = get_config(t)
        sp = cfg["sp"]
        noise_intensity = cfg["noise_intensity"]
        h1_switch, h2_switch = cfg["switches"]
        alfa1, alfa2 = cfg["alfas"]

        simulator.update_alfas(alfa1, alfa2)

        start_time = time.perf_counter()
        response = NMPC(
            {
                "h1": h_sensor[0] if h1_switch else None,
                "h2": h_sensor[1] if h2_switch else None,
                "sp": sp,
            }
        )
        elapsed = time.perf_counter() - start_time

        q = response["q"]
        h_sim = simulator.get_next_point(q, h_sim[0], h_sim[1])  # type: ignore
        h_sensor = add_noise(h_sim, noise_intensity, rng)

        records.append(
            {
                "t": t,
                "request_duration": elapsed,
                "optimization_status": response.get("status", 0),
                "objective_func_calls": response.get("objective_func_calls", 1),
            }
        )

        t += simulator.dt

    return records


def run_benchmark(t_end: float, n_runs: int = 100) -> None:
    solvers = [
        ("scipy", NMPC_scipy, "output/benchmark-scipy.csv"),
        ("pirnn", NMPC_pirnn, "output/benchmark-pirnn.csv"),
    ]

    for run_idx in range(1, n_runs + 1):
        print(f"\n{'=' * 50}")
        print(f"Run {run_idx}/{n_runs}")
        print(f"{'=' * 50}")

        for name, NMPC, output_path in solvers:
            print(f"  [{name}] Running...", end=" ", flush=True)
            records = run_once(NMPC, t_end, run_idx)

            for row in records:
                push_benchmark({"run": run_idx, **row}, output_path)

            durations = [r["request_duration"] * 1000 for r in records]
            print(
                f"done — avg={np.mean(durations):.1f}ms  max={np.max(durations):.1f}ms"
            )

    print("\nBenchmark complete.")


if __name__ == "__main__":
    run_benchmark(t_end=1.5 * 60 * 60, n_runs=100)
