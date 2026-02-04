from typing import NotRequired, TypedDict


class ApiRequest(TypedDict):
    h1: NotRequired[float]
    h2: NotRequired[float]
    sp: float


class ApiResponse(TypedDict):
    h1: float
    h2: float
    q: float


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
