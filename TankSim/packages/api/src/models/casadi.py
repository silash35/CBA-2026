import numpy as np
from common.lib.simulator import simulator


def casadi_model(history: np.ndarray) -> np.ndarray:
    h1, h2, q = history[-1]

    h_next = simulator.get_next_point(q, h1, h2)

    return np.array(h_next)
