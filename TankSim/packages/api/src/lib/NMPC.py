import numpy as np
from common.types.model import Model
from lib.config import q_max, q_min
from scipy.optimize import minimize


class NMPC:
    ny = 2
    """Number of outputs"""

    nu = 1
    """Number of inputs"""

    Hp = 30
    """Prediction horizon"""

    Hc = 4
    """Control horizon"""

    Q = np.array([0, 1.5])
    """Penalization weight for setpoint deviation"""

    R = 1.0
    """Penalization weight for control action"""

    du_max = 5.0
    """Maximum change in control action per time step"""

    def __init__(self, model: Model):
        self.model = model
        self.du0 = np.zeros(self.Hc)

    def simulate(self, history, u_seq, bias):
        hist = history.copy()
        y = np.empty((self.Hp, self.ny))

        for k, uk in enumerate(u_seq):
            y[k] = self.model(hist) + bias

            hist[:-1] = hist[1:]
            hist[-1] = np.array([y[k][0], y[k][1], uk])

        return y

    def build_u_sequence(self, du, history):
        u0 = history[-1, 2]
        return u0 + np.cumsum(np.pad(du, (0, self.Hp - self.Hc)))

    def cost(self, du, history, sp, bias):
        u_seq = self.build_u_sequence(du, history)
        y = self.simulate(history, u_seq, bias)

        err = y - sp
        return float(np.sum(self.Q * err**2) + np.sum(self.R * du**2))

    def u_min_constraint(self, du, history):
        return self.build_u_sequence(du, history) - q_min

    def u_max_constraint(self, du, history):
        return q_max - self.build_u_sequence(du, history)

    def solve(self, history, sp, bias):
        constraints = [
            {"type": "ineq", "fun": lambda du: self.u_min_constraint(du, history)},
            {"type": "ineq", "fun": lambda du: self.u_max_constraint(du, history)},
        ]

        res = minimize(
            self.cost,
            self.du0,
            args=(history, sp, bias),
            method="SLSQP",
            constraints=constraints,
            options={"eps": 1e-2, "maxiter": 200},
        )

        du_opt = res.x
        u0 = history[-1, 2]
        u_k = u0 + du_opt[0]

        # warm start
        self.du0[:-1] = du_opt[1:]
        self.du0[-1] = du_opt[-1]

        return float(u_k), res.status, res.nfev
