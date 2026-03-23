import time

import numpy as np
from common.lib.api import NMPC_pirnn
from common.lib.database import push
from common.lib.simulator import simulator
from common.types.data import Data

RNG = np.random.default_rng(seed=42)


def add_noise(h_values: list[float], noise_intensity: float) -> list[float]:
    h = np.array(h_values)
    noise = RNG.normal(loc=0.0, scale=noise_intensity, size=2)
    return (h + noise).tolist()


def get_config(t: float) -> dict:
    if t < 250:
        sp = 10.3644
    elif t < 2800:
        sp = 24.0
    else:
        sp = 11.0

    if t < 2600:
        switches = [True, True]
    else:
        switches = [False, False]

    return {
        "sp": sp,
        "noise_intensity": 0.5,
        "switches": switches,
        "alfas": [0.56, 0.3],
    }


def run(t_end: float) -> None:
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
        response = NMPC_pirnn(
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
        h_sim = simulator.get_next_point(q, h_sim[0], h_sim[1])
        h_sensor = add_noise(h_sim, noise_intensity)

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
        }
        push(data)

        print(
            f"[t={t:7.1f}s] "
            f"sp={sp:.2f}  h1={h_sensor[0]:.4f}  h2={h_sensor[1]:.4f}  "
            f"q={q:.4f}  API={elapsed * 1000:.1f}ms"
        )

        t += simulator.dt

    print(f"\nSimulation complete — t_final={t:.1f}s")


if __name__ == "__main__":
    run(1.5 * 60 * 60)
