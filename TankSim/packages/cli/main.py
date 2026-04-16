import time

import numpy as np
from common.lib.api import NMPC_pirnn as NMPC
from common.lib.database import push
from common.lib.simulator import simulator
from common.types.data import Data
from lib.config import get_config, simulation_time
from lib.utils import add_noise


def run(t_end: float) -> None:
    rng = np.random.default_rng(42)

    h_sim: list[float] = [2.9745, 10.3644]
    h_sensor: list[float] = h_sim[:]
    t: float = 0.0

    while True:
        if t_end is not None and t >= t_end:
            break

        cfg = get_config(t)
        sp = cfg["sp"]
        noise_intensity = cfg["noise_intensity"]
        h1_switch, h2_switch = cfg["switches"]
        alfa1, alfa2 = cfg["alfas"]

        # Update alfas in the simulator
        simulator.update_alfas(alfa1, alfa2)

        # NMPC API call
        start_time = time.perf_counter()
        response = NMPC(
            {
                "h1": h_sensor[0] if h1_switch else None,
                "h2": h_sensor[1] if h2_switch else None,
                "sp": sp,
            }
        )
        elapsed = time.perf_counter() - start_time

        h1_API = response["h1"]
        h2_API = response["h2"]
        q = response["q"]

        # Internal simulator step
        h_sim = simulator.get_next_point(q, h_sim[0], h_sim[1])  # type: ignore
        h_sensor = add_noise(h_sim, noise_intensity, rng)

        # Persist state
        data: Data = {
            "t": t,
            "sp": sp,
            "h1_switch": h1_switch,
            "h2_switch": h2_switch,
            "h1_sensor": h_sensor[0],
            "h2_sensor": h_sensor[1],
            "q": q,
            "h1_API": h1_API,
            "h2_API": h2_API,
            "request_duration": elapsed,
            "optimization_status": response.get("status", 0),
            "objective_func_calls": response.get("objective_func_calls", 1),
        }
        push(data, "output/pirnn-nmpc-mismatch.csv")

        print(
            f"[t={t:7.1f}s] "
            f"sp={sp:.2f}  h1={h_sensor[0]:.4f}  h2={h_sensor[1]:.4f}  "
            f"q={q:.4f}  API={elapsed * 1000:.1f}ms"
        )

        t += simulator.dt

    print(f"\nSimulation complete — t_final={t:.1f}s")


if __name__ == "__main__":
    run(simulation_time)
