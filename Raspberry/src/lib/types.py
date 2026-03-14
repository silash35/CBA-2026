from typing import NotRequired, TypedDict


class ControllerRequest(TypedDict):
    """h1(k), h2(k), sp(k)"""

    h1: NotRequired[float | None]
    h2: NotRequired[float | None]
    sp: float


class ControllerResponse(TypedDict):
    """h1(k+1), h2(k+1), q(k+1)"""

    h1: float
    h2: float
    q: float
    status: NotRequired[int]
