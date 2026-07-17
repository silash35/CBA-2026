import numpy as np
import pandas as pd

# Load data
scipy_data = pd.read_csv("output/lsoda-nmpc.csv")
pirnn_data = pd.read_csv("output/nmpc-pirnn.csv")


def compute_metrics(df):
    error = df["sp"] - df["h2_sensor"]

    # Sampling period (assumed constant)
    dt = np.mean(np.diff(df["t"]))

    # IAE
    iae = np.sum(np.abs(error)) * dt

    # RMSE
    rmse = np.sqrt(np.mean(error**2))

    return iae, rmse


iae_scipy, rmse_scipy = compute_metrics(scipy_data)
iae_pirnn, rmse_pirnn = compute_metrics(pirnn_data)

print("NMPC Phenomenological")
print(f"  IAE  = {iae_scipy:.4f}")
print(f"  RMSE = {rmse_scipy:.4f}\n")

print("NMPC PIRNN")
print(f"  IAE  = {iae_pirnn:.4f}")
print(f"  RMSE = {rmse_pirnn:.4f}")
