import numpy as np
from scipy.integrate import solve_ivp

g = 980.665  # Gravity [cm/s²]


class Simulator:
    dt = 10

    def __init__(self, alfa_1=0.56, alfa_2=0.30, D=29.7, d=0.8):
        """
        Parameters:
        alfa_1 : Flow coefficient of the valve in the first tank.
        alfa_2 : Flow coefficient of the valve in the second tank.
        D : Internal diameter of the reservoir (cm).
        d : Internal diameter of the pipe (cm).
        """
        self.alfa_1 = alfa_1
        self.alfa_2 = alfa_2

        R = D / 2
        s = np.pi * (d / 2) ** 2

        self.s_1 = s
        self.s_2 = s
        self.R = R

    def update_alfas(self, alfa_1: float, alfa_2: float):
        self.alfa_1 = alfa_1
        self.alfa_2 = alfa_2

    def edo(self, t, Y, q):
        h1, h2 = Y

        # Prevent numerical issues with sqrt of negative values
        h1 = max(h1, 0)
        h2 = max(h2, 0)

        dh1dt = (q - self.alfa_1 * self.s_1 * np.sqrt(2 * g * h1)) / (
            np.pi * (2 * self.R * h1 - h1**2)
        )

        dh2dt = (
            self.alfa_1 * self.s_1 * np.sqrt(2 * g * h1)
            - self.alfa_2 * self.s_2 * np.sqrt(2 * g * h2)
        ) / (np.pi * (2 * self.R * h2 - h2**2))

        return [dh1dt, dh2dt]

    def get_next_point(self, q_current: float, h1_current: float, h2_current: float):
        sol = solve_ivp(
            fun=lambda t, y: self.edo(t, y, q_current),
            t_span=(0, self.dt),
            y0=[h1_current, h2_current],
            method="LSODA",
            t_eval=[self.dt],
        )

        h_next = sol.y[:, -1]
        return float(h_next[0]), float(h_next[1])


simulator = Simulator()
