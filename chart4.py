import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys

CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("../CAM-01-SRV-lvm0.csv")
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("output.png")
COLS = ["Timestamp", "Hostname", "DiskNumber", "Type", "Offset", "Size", "ResponseTime"]
df = pd.read_csv(CSV, header=None, names=COLS)
df["Size_KiB"] = df["Size"] / 1024
df["ResponseTime_ms"] = df["ResponseTime"] / 10000

fig, ax = plt.subplots()
data = [df.loc[df.Type == op, "ResponseTime_ms"] for op in ["Read", "Write"]]
ax.boxplot(data, labels=["Read", "Write"], showfliers=False)
ax.set_yscale("log"); ax.set_title("Response Time Distribution by Operation")
ax.set_ylabel("Response time (ms, log scale)")
plt.tight_layout(); plt.savefig(OUT, dpi=180)
