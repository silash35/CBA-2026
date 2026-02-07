import logging

import numpy as np
from fastapi import FastAPI, Request

from lib.config import STEPS, h1_0, h2_0, q_0
from lib.model import neural_network
from lib.NMPC import nmpc
from lib.PID import pid
from lib.types import ControllerRequest, ControllerResponse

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
    data: ControllerRequest = await request.json()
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

    response: ControllerResponse = {"h1": nn_output[0], "h2": nn_output[1], "q": q}
    print("Sending:", response)

    return response


bias = np.array([0.0, 0.0])
nmpc_input = np.array([[h1_0, h2_0, q_0]] * STEPS)  # shape (STEPS, INPUT_SIZE)
q = q_0


@app.post("/NMPC")
async def nmpc_controller(request: Request):
    global nn_output, nn_input, bias, q
    # Read data
    data: ControllerRequest = await request.json()
    print("Received:", data)

    h1 = float(data.get("h1") or nn_output[0])
    h2 = float(data.get("h2") or nn_output[1])
    sp = float(data["sp"])

    # Bias for offset-free control
    alpha = 0.01  # Smoothing factor for bias update
    # Only update bias if we have valid measurements
    if "h1" in data and data["h1"] is not None:
        raw = h1 - nn_output[0]
        bias[0] = (1 - alpha) * bias[0] + alpha * raw

    if "h2" in data and data["h2"] is not None:
        raw = h2 - nn_output[1]
        bias[1] = (1 - alpha) * bias[1] + alpha * raw

    # NMPC control
    nmpc_input[:-1] = nmpc_input[1:]
    nmpc_input[-1] = np.concatenate([nn_output, [q]])
    q = nmpc(nmpc_input, sp, bias)

    # Shift history up
    nn_input[:-1] = nn_input[1:]
    nn_input[-1] = [h1, h2, q]

    # Get NN prediction
    nn_output = neural_network(nn_input).tolist()

    response: ControllerResponse = {"h1": nn_output[0], "h2": nn_output[1], "q": q}
    print("Sending:", response)

    return response
