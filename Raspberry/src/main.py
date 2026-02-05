import numpy as np
from fastapi import FastAPI, Request

from lib.config import STEPS, h1_0, h2_0, q_0
from lib.model import neural_network
from lib.NMPC import nmpc
from lib.PID import pid
from lib.types import ControllerRequest, ControllerResponse

app = FastAPI()

fallback = np.array([h1_0, h2_0, q_0])
nn_input = np.array([[h1_0, h2_0, q_0]] * STEPS)  # shape (STEPS, INPUT_SIZE)


@app.get("/")
async def root():
    return {"message": "Hello from Raspberry Pi!"}


@app.post("/PID")
async def pid_controller(request: Request):
    global fallback, nn_input
    # Read data
    data: ControllerRequest = await request.json()
    print("Received:", data)

    h1 = float(data.get("h1") or fallback[0])
    h2 = float(data.get("h2") or fallback[1])
    sp = float(data["sp"] or fallback[2])

    # PID control
    error = sp - h2
    q = pid.calculate(error)

    # Shift history up
    nn_input[:-1] = nn_input[1:]
    nn_input[-1] = [h1, h2, q]

    # Get NN prediction
    nn_output = neural_network(nn_input).tolist()

    # Update fallback
    fallback = nn_output
    h1, h2 = nn_output

    response: ControllerResponse = {"h1": h1, "h2": h2, "q": q}
    print("Sending:", response)

    return response


@app.post("/NMPC")
async def nmpc_controller(request: Request):
    global fallback, nn_input, du0
    # Read data
    data: ControllerRequest = await request.json()
    print("Received:", data)

    h1 = float(data.get("h1") or fallback[0])
    h2 = float(data.get("h2") or fallback[1])
    sp = float(data["sp"] or fallback[2])

    # NMPC control
    q = nmpc(nn_input, sp)

    # Shift history up
    nn_input[:-1] = nn_input[1:]
    nn_input[-1] = [h1, h2, q]

    # Get NN prediction
    nn_output = neural_network(nn_input).tolist()

    # Update fallback
    fallback = nn_output
    h1, h2 = nn_output

    response: ControllerResponse = {"h1": h1, "h2": h2, "q": q}
    print("Sending:", response)

    return response
