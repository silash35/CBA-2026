# TankSim

TankSim is the Hardware-in-the-Loop environment used in the CBA 2026 paper. It simulates two cascaded spherical tanks and exchanges data over HTTP with a controller API, which can run on the same computer or on a Raspberry Pi.

## Structure

| Folder | Description |
| --- | --- |
| `packages/api/` | Controller, built with FastAPI. Contains the NMPC (SciPy SLSQP), the PIRNN (ONNX Runtime), the phenomenological model, the bias correction filter, and a PI controller. |
| `packages/common/` | Code shared between packages: tank simulator (LSODA), HTTP client, CSV logging, and data types. |
| `packages/ui/` | Graphical interface (PySide6/QML) with real-time level and flow charts. |
| `packages/cli/` | Scripts for automated experiments, benchmarks, metrics, and figures. |
| `output/` | CSV files with the experiment results. |

## Requirements

- [uv](https://docs.astral.sh/uv/)

## Installation

Run all commands from the `TankSim/` folder, since the code uses relative paths.

```bash
uv sync --all-packages
```

The API loads the neural network from `../PyTorch/results/pirnn.onnx`.

## Running

Start the API first and keep it running:

```bash
uv run fastapi run ./packages/api/src/main.py
```

Then, in another terminal, choose one of the clients.

**Graphical interface** (results are saved to `output/data.csv`):

```bash
uv run packages/ui/src/main.py
```

In the interface, you can start or pause the simulation, change its speed, adjust the setpoint, noise, and valve coefficients, and turn the sensors on or off.

**Automated experiment** (scenario defined in `packages/cli/lib/config.py`):

```bash
uv run packages/cli/main.py
```

> The API keeps the controller state in memory. Restart it before each new experiment.

## Running on a Raspberry Pi

1. Clone the repository on the Raspberry Pi, install the dependencies, and start the API.
2. On your computer, set `url` in `packages/common/common/lib/api.py` to the Raspberry Pi address, for example `http://192.168.1.8:8000`.
3. Run the graphical interface or the automated experiment on your computer.

## API Endpoints

| Method | Route | Description |
| --- | --- | --- |
| `GET` | `/` | Connection test |
| `POST` | `/NMPC/pirnn` | NMPC with the PIRNN as internal model |
| `POST` | `/NMPC/scipy` | NMPC with the phenomenological model |
| `POST` | `/PID` | PID controller with the PIRNN as virtual analyzer |

The request body contains `sp` and, optionally, `h1` and `h2`. When a level is missing, the API uses the PIRNN or model estimate.

## Results and Figures

| Command | Description |
| --- | --- |
| `uv run packages/cli/benchmark.py` | Measures response times for both models |
| `uv run packages/cli/plot-benchmark.py` | Generates the benchmark figures |
| `uv run packages/cli/compare.py` | Computes IAE and RMSE |
| `uv run packages/cli/generate-images.py` | Generates the time response figure |

Figures are saved to `../LaTeX/common/figures/`.
