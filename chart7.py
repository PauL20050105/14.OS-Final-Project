import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys

CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("CAM-01-SRV-lvm0.csv")
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("chart7.png")
COLS = ["Timestamp", "Hostname", "DiskNumber", "Type", "Offset", "Size", "ResponseTime"]
df = pd.read_csv(CSV, header=None, names=COLS)

# Convert Windows FILETIME (100-ns ticks) to UTC and response time to ms.
df["time_utc"] = pd.to_datetime(
    df["Timestamp"] / 10_000_000 - 11644473600, unit="s", utc=True
)
df["hour"] = df["time_utc"].dt.floor("h")
df["latency_ms"] = df["ResponseTime"] / 10000

# Rank the 168 hours by request count and split them into three equal groups.
hourly = df.groupby("hour").size().rename("requests").reset_index()
q1, q2 = hourly["requests"].quantile([1/3, 2/3]).tolist()
def activity(n):
    if n <= q1:
        return "Low"
    if n <= q2:
        return "Medium"
    return "High"

hourly["activity"] = hourly["requests"].map(activity)
df = df.merge(hourly[["hour", "activity"]], on="hour", how="left")

stats = df.groupby(["activity", "Type"])["latency_ms"].agg(
    median="median", p95=lambda x: x.quantile(0.95)
).reset_index()

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
for ax, metric, title in zip(
    axes, ["median", "p95"],
    ["Median response time", "95th-percentile response time"]
):
    pivot = stats.pivot(index="activity", columns="Type", values=metric)
    pivot = pivot.reindex(["Low", "Medium", "High"])
    pivot.plot(kind="bar", ax=ax)
    ax.set_title(title)
    ax.set_xlabel("Hourly workload intensity")
    ax.set_ylabel("Response time (ms)")
    ax.tick_params(axis="x", rotation=0)
    ax.legend(title="Operation")
fig.suptitle("Response Time by Hourly Workload Intensity", fontweight="bold")
fig.tight_layout()
plt.savefig(OUT, dpi=180, bbox_inches="tight")
