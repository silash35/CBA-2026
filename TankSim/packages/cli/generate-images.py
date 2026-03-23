import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from common.lib.simulator import simulator

plt.rcParams["axes.grid"] = True
plt.rcParams["axes.axisbelow"] = True

data_name = "data"
data = pd.read_csv(f"output/{data_name}.csv")

sensor_off_time = None
sensor_on_time = None

prev_value = True  # assumindo que começa ligado

for index, value in data["h2_switch"].astype(bool).items():
    if prev_value and not value and sensor_off_time is None:
        sensor_off_time = (index * simulator.dt) / (60 * 60)  # type: ignore

    if (
        not prev_value
        and value
        and sensor_off_time is not None
        and sensor_on_time is None
    ):
        sensor_on_time = (index * simulator.dt) / (60 * 60)  # type: ignore
        break

    prev_value = value

t = (data.index * simulator.dt) / (60 * 60)

# Plot two subplots: one for flow rate and another for levels
fig, ax = plt.subplots(
    2,
    figsize=(10, 4.5),
    layout="constrained",
    gridspec_kw={"height_ratios": [1, 1.5]},
    sharex=True,
    dpi=300,
)

ax[1].plot(
    t,
    data["sp"],
    label="$\\mathbf{y}_{\\mathrm{sp}}$",
    linestyle="--",
    color="tab:red",
)

ax[0].plot(t, data["q"])
ax[0].set_ylabel("Vazão / (cm$^3\\cdot$s$^{-1}$)")

ax[1].plot(t, data["h1_API"], label="$h_1$ (PIRNN)", color="tab:orange")
ax[1].scatter(t, data["h1_sensor"], label="$h_1$ (Planta)", color="tab:brown", s=1)
# ax[1].plot(t, data["h1_sensor"], label="$h_1$ (Planta)", color="tab:brown", linestyle="dotted")

ax[1].plot(t, data["h2_API"], label="$h_2$ (PIRNN)", color="tab:purple")
ax[1].scatter(t, data["h2_sensor"], label="$h_2$ (Planta)", color="tab:blue", s=1)
# ax[1].plot(t, data["h2_sensor"], label="$h_2$ (Planta)", color="tab:blue", linestyle="dotted")

if sensor_off_time is not None:
    ax[1].axvline(x=sensor_off_time, linestyle="dashdot", color="black")
    ax[1].annotate(
        "Interrupção das medições",
        xy=(sensor_off_time, 10),
        xytext=(sensor_off_time - 0.35, 13),
        # xytext=(sensor_off_time - 0.42, 9),
        arrowprops=dict(arrowstyle="->", color="black"),
    )
if sensor_on_time is not None:
    ax[1].axvline(x=sensor_on_time, linestyle="dashdot", color="black")
    ax[1].annotate(
        "Retomada das medições",
        xy=(sensor_on_time, 10),
        xytext=(sensor_on_time - 0.42, 9),
        arrowprops=dict(arrowstyle="->", color="black"),
    )

ax[1].set_ylabel("Nível / cm")
ax[1].set_xlabel("Tempo / h")
ax[1].legend(loc="upper right")

plt.savefig(f"../LaTeX/common/figures/hil-{data_name}.png")

# Time taken for API response
fig, ax = plt.subplots(figsize=(5, 3), layout="constrained", dpi=300)

sns.histplot(data=data, x="request_duration", kde=True, ax=ax, stat="count", bins=30)
ax.set_xlabel("Tempo de resposta / s")
ax.set_ylabel("Frequência")

plt.savefig(f"../LaTeX/common/figures/hil-{data_name}-duration.png")
print(f"Max time: {max(data['request_duration']):.4f}s")
print(f"Average time: {data['request_duration'].mean():.4f}s")
print(f"Min time: {min(data['request_duration']):.4f}s")
