import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

plt.rcParams["axes.grid"] = True
plt.rcParams["axes.axisbelow"] = True

scipy_data = pd.read_csv("output/benchmark-scipy.csv")
pirnn_data = pd.read_csv("output/benchmark-pirnn.csv")

# --- Response Time (Boxplot) ---
scipy_data["solver"] = "NMPC-fenomenológico"
pirnn_data["solver"] = "NMPC-PIRNN"
data = pd.concat([scipy_data, pirnn_data], ignore_index=True)

plt.rcParams.update({"font.size": 28})
fig, (ax1, ax2) = plt.subplots(
    1,
    2,
    figsize=(16, 5),
    sharey=True,
    gridspec_kw={"width_ratios": [5, 1]},
    layout="constrained",
    dpi=300,
)

sns.boxplot(data=data, x="request_duration", y="solver", hue="solver", gap=0.3, ax=ax1)
ax1.set_xlim(0, 1.4)
ax1.set_xlabel("Tempo de resposta / s")
ax1.set_ylabel("")

sns.boxplot(data=data, x="request_duration", y="solver", hue="solver", ax=ax2)
ax2.set_xlim(1.4, data["request_duration"].max() * 1.05)
ax2.set_xlabel("")
ax2.set_ylabel("")

plt.savefig("../LaTeX/common/figures/benchmark-duration.png", dpi=300)
plt.close()


plt.rcParams.update({"font.size": 12})
for solver, group in [("NMPC-fenomenológico", scipy_data), ("NMPC-PIRNN", pirnn_data)]:
    print(f"[{solver}]")
    print(f"  Max:  {group['request_duration'].max():.2f}s")
    print(f"  Mean: {group['request_duration'].mean():.2f}s")
    print(f"  Min:  {group['request_duration'].min():.2f}s")
    print()

# --- Number of Objective Function Calls (Bar chart) ---
calls_summary = (
    data.groupby(["solver", "objective_func_calls"]).size().reset_index(name="count")
)

fig, ax = plt.subplots(figsize=(16, 3), layout="constrained", dpi=300)
sns.barplot(
    data=calls_summary,
    x="objective_func_calls",
    y="count",
    hue="solver",
    palette="tab10",
    ax=ax,
)
ax.set_xlabel("Número de chamadas à função objetivo")
ax.set_ylabel("")
ax.legend()
plt.savefig("../LaTeX/common/figures/benchmark-calls.png")
plt.close()
