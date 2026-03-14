from typing import NotRequired, TypedDict


class ApiRequest(TypedDict):
    """h1(k), h2(k), sp(k)"""

    h1: NotRequired[float | None]
    h2: NotRequired[float | None]
    sp: float


class ApiResponse(TypedDict):
    """h1(k+1), h2(k+1), q(k+1)"""

    h1: float
    h2: float
    q: float
    status: NotRequired[int]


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
