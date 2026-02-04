from fastapi import FastAPI, Request

from lib.PID import pid

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}


@app.post("/PID")
async def pid_controller(request: Request):
    data = await request.body()
    text = data.decode().strip()

    print("Received:", text)

    # espera: "h1 h2 sp"
    h1, h2, sp = map(float, text.split(","))

    error = sp - h2
    q = pid.calculate(error)

    response = {"h1": h1, "h2": h2, "q": q}
    print("Sending:", response)

    return response
