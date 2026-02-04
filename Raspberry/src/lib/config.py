# Simulation parameters
dt = 10  # [s]

# Controller parameters
kp = 1.5
ki = 0.0015
kd = 0

# starting steady state
h1_0 = 2.9745
h2_0 = 10.3644
sp_0 = 10.3644
q_0 = 21.5

# Safety limits
q_min = 21.5
q_max = 34.0

# Neural Network parameters
INPUT_SIZE = 3
STEPS = 2
OUTPUT_SIZE = 2
