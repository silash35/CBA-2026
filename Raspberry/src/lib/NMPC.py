from typing import Final

import numpy as np
from scipy.optimize import minimize

from lib.config import q_max, q_min
from lib.model import neural_network

ny: Final = 1
"""Number of outputs"""

nx: Final = 2
"""Number of states"""

nu: Final = 1
"""Number of inputs"""

Hp: Final = 30
"""Prediction horizon"""

Hc: Final = 4
"""Control horizon"""

Q: Final = 1.5
"""Penalization Weight for setpoint deviation"""

R: Final = 1.0
"""Penalization weight for control action"""

du_max: Final = 5.0
"""Maximum change in control action per time step"""


def simulate(history: np.ndarray, u_seq: np.ndarray, bias: np.ndarray) -> np.ndarray:
    """
    Open-loop simulation function for NMPC

    :param history: shape (STEPS, INPUT_SIZE)
    :param u_seq: shape (Hp,) control sequence over prediction horizon
    :param bias: shape (OUTPUT_SIZE,) output mismatch compensation term
    :return y: shape (OUTPUT_SIZE,)
    """
    hist = history.copy()  # Good practive: avoid modifying parameters in-place

    y = np.empty(Hp)

    for k, uk in enumerate(u_seq):
        xk = neural_network(hist) + bias

        y[k] = xk[1]

        hist[:-1] = hist[1:]
        hist[-1] = np.array([xk[0], xk[1], uk])

    return y


def build_u_sequence(du, history):
    """Convert Δu sequence to full control sequence u over Hp."""
    u0 = history[-1, 2]
    u = u0 + np.cumsum(np.pad(du, (0, Hp - Hc)))
    return u


def J(du: np.ndarray, history: np.ndarray, sp: float, bias: np.ndarray) -> float:
    """Cost function for NMPC"""
    u_seq = build_u_sequence(du, history)
    y = simulate(history, u_seq, bias)

    err = y - sp
    J = np.sum(Q * err**2) + np.sum(R * du**2)

    return float(J)


def u_min_constraint(du, history):
    u = build_u_sequence(du, history)
    return u - q_min


def u_max_constraint(du, history):
    u = build_u_sequence(du, history)
    return q_max - u


du0 = np.zeros(Hc)  # Initial guess for NMPC


def nmpc(history: np.ndarray, sp: float, bias: np.ndarray) -> tuple[float, int]:
    """
    Solves the finite-horizon optimal control problem using the neural
    network predictive model and returns the first control action to be
    applied.

    :param history: shape (STEPS, INPUT_SIZE) history used by the predictor
    :param sp: setpoint for the controlled output (h2)
    :param bias: output mismatch compensation term (offset-free correction)
    :return u_k: optimal control action at current time step
    :return status: optimization status
    """
    global du0

    # bounds = [(-du_max, du_max)] * Hc
    constraints = [
        {"type": "ineq", "fun": lambda du: u_min_constraint(du, history)},
        {"type": "ineq", "fun": lambda du: u_max_constraint(du, history)},
    ]

    res = minimize(
        J,
        du0,
        args=(history, sp, bias),
        method="SLSQP",
        constraints=constraints,
        options={"eps": 1e-2, "maxiter": 200},
    )

    du_opt = res.x
    u0 = history[-1, 2]
    u_k = u0 + du_opt[0]

    # Update initial guess for next iteration
    du0[:-1] = du_opt[1:]
    du0[-1] = du_opt[-1]

    return float(u_k), res.status
