from typing import NotRequired, TypedDict


class ApiRequest(TypedDict):
    """h1(k), h2(k), sp(k)"""

    h1: NotRequired[float | None]
    h2: NotRequired[float | None]
    sp: float


class ApiResponse(TypedDict):
    """h1(k+1), h2(k+1), q(k+1), status"""

    h1: float
    h2: float
    q: float
    status: NotRequired[int]
    objective_func_calls: NotRequired[int]
