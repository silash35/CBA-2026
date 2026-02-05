from .config import dt, q_max, q_min, sp_0

kp = 1.5
ki = 0.0015
kd = 0


class PID:
    def __init__(self):
        self.integral = sp_0 / ki
        self.last_error = 0.0

        # anti-windup limits
        self.max_integral = q_max / ki if ki != 0 else 0.0
        self.min_integral = q_min / ki if ki != 0 else 0.0

    def calculate(self, error: float) -> float:
        # Proportional
        p = kp * error

        # Integral (trapezoidal integration)
        self.integral += (self.last_error + error) * dt / 2

        # clamp integral
        if self.integral > self.max_integral:
            self.integral = self.max_integral
        elif self.integral < self.min_integral:
            self.integral = self.min_integral

        i = ki * self.integral

        # Derivative
        d = kd * ((error - self.last_error) / dt)

        # Output
        output = p + i + d

        # clamp output
        if output > q_max:
            output = q_max
        elif output < q_min:
            output = q_min

        self.last_error = error

        return output


pid = PID()
