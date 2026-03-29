from typing import TypedDict


class Data(TypedDict):
    t: float
    sp: float

    h1_switch: bool
    h2_switch: bool

    h1_sensor: float
    h2_sensor: float

    q: float
    h1_API: float
    h2_API: float
    request_duration: float
    optimization_status: int
    objective_func_calls: int
