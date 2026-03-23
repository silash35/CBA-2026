from collections.abc import Callable

import numpy as np

Model = Callable[[np.ndarray], np.ndarray]
