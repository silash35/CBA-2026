from typing import Final

# Simulation parameters
dt: Final = 10  # [s]

# starting steady state
h1_0: Final = 2.9745
h2_0: Final = 10.3644
sp_0: Final = 10.3644
q_0: Final = 21.5

# Safety limits
q_min: Final = 21.5
q_max: Final = 34.0

# Neural Network parameters
INPUT_SIZE: Final = 3
STEPS: Final = 2
OUTPUT_SIZE: Final = 2
