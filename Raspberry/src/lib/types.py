from typing import NotRequired, TypedDict


class ControllerRequest(TypedDict):
    h1: NotRequired[float]
    h2: NotRequired[float]
    sp: float


class ControllerResponse(TypedDict):
    h1: float
    h2: float
    q: float
