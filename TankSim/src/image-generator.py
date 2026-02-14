import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from lib.simulator import simulator

plt.rcParams["axes.grid"] = True
plt.rcParams["axes.axisbelow"] = True

data_name = "pirnn-nmpc"
data = pd.read_csv(f"{data_name}.csv")

sensor_off_time = 0
for index, value in data["h2_switch"].astype(bool).items():
    if not value:
        sensor_off_time = (index * simulator.dt) / (60 * 60)
        break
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

ax[0].plot(t, data["q"])
ax[0].set_ylabel("Vazão / (cm$^3\\cdot$s$^{-1}$)")

ax[1].plot(t, data["h1_API"], label="$h_1$ (PIRNN)", color="tab:orange")
ax[1].scatter(t, data["h1_sensor"], label="$h_1$ (Planta)", color="tab:brown", s=1)

ax[1].plot(t, data["h2_API"], label="$h_2$ (PIRNN)", color="tab:purple")
ax[1].scatter(t, data["h2_sensor"], label="$h_2$ (Planta)", color="tab:blue", s=1)

ax[1].plot(
    t,
    data["sp"],
    label="$\\mathbf{y}_{\\mathrm{sp}}$",
    linestyle="--",
    color="tab:red",
)

ax[1].axvline(x=sensor_off_time, linestyle="dashdot", color="black")
ax[1].annotate(
    "Interrupção das medições",
    xy=(sensor_off_time, 10),
    xytext=(sensor_off_time - 0.30, 13),
    # xytext=(sensor_off_time - 0.30, 4),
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
