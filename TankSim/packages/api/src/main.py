import logging

import numpy as np
from common.types.api import ApiRequest, ApiResponse
from fastapi import FastAPI, Request
from lib.config import STEPS, h1_0, h2_0, q_0
from lib.NMPC import NMPC
from lib.PID import pid
from models.pirnn import neural_network
from models.scipy import scipy_model

# Disable uvicorn access logs
logging.getLogger("uvicorn.access").setLevel(logging.WARNING)

app = FastAPI()

nn_input = np.array([[h1_0, h2_0, q_0]] * STEPS)  # shape (STEPS, INPUT_SIZE)
nn_output = np.array([h1_0, h2_0])  # shape (OUTPUT_SIZE,)


@app.get("/")
async def root():
    return {"message": "Hello from Raspberry Pi!"}


@app.post("/PID")
async def pid_controller(request: Request):
    global nn_output, nn_input
    # Read data
    data: ApiRequest = await request.json()
    print("Received:", data)

    h1 = float(data.get("h1") or nn_output[0])
    h2 = float(data.get("h2") or nn_output[1])
    sp = float(data["sp"])

    # PID control
    error = sp - nn_output[1]
    q = pid.calculate(error)

    # Shift history up
    nn_input[:-1] = nn_input[1:]
    nn_input[-1] = [h1, h2, q]

    # Get NN prediction
    nn_output = neural_network(nn_input).tolist()

    response: ApiResponse = {"h1": nn_output[0], "h2": nn_output[1], "q": q}
    print("Sending:", response)

    return response


bias = np.array([0.0, 0.0])
nmpc_input = np.array([[h1_0, h2_0, q_0]] * STEPS)  # shape (STEPS, INPUT_SIZE)
q = q_0

MODELS = {
    "pirnn": neural_network,
    "scipy": scipy_model,
}


@app.post("/NMPC/{model_name}")
async def nmpc_controller(model_name: str, request: Request):
    global nn_output, nn_input, bias, q

    if model_name not in MODELS:
        return {"error": f"Model '{model_name}' not found"}
    model = MODELS[model_name]

    # Read data
    data: ApiRequest = await request.json()
    # print("Received:", data)

    h1 = float(data.get("h1") or nn_output[0])
    h2 = float(data.get("h2") or nn_output[1])
    sp = np.array([0.0, float(data["sp"])])

    # Bias for offset-free control
    beta = 0.01  # Smoothing factor for bias update
    raw: np.ndarray = np.array([h1, h2]) - np.asarray(nn_output)
    bias = (1 - beta) * bias + beta * raw

    # NMPC control
    nmpc = NMPC(model)

    nmpc_input[:-1] = nmpc_input[1:]
    nmpc_input[-1] = np.concatenate([nn_output, [q]])
    q, status, objective_func_calls = nmpc.solve(nmpc_input, sp, bias)

    # Shift history up
    nn_input[:-1] = nn_input[1:]
    nn_input[-1] = [h1, h2, q]

    # Get NN prediction
    nn_output = model(nn_input).tolist()

    response: ApiResponse = {
        "h1": nn_output[0],
        "h2": nn_output[1],
        "q": q,
        "status": status,
        "objective_func_calls": objective_func_calls,
    }
    # print("Sending:", response)

    return response
