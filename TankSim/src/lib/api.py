import requests

from lib.types import ApiRequest, ApiResponse

url = "http://127.0.0.1:8000"  # "http://192.168.1.8:8000"


def PID(api_request: ApiRequest) -> ApiResponse:
    response = requests.post(url + "/PID", json=api_request)
    return response.json()


def NMPC(api_request: ApiRequest) -> ApiResponse:
    response = requests.post(url + "/NMPC", json=api_request)
    return response.json()
