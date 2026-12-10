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

bins = [0, 4, 16, 64, 256, 1024, float("inf")]
labels = ["≤4", "4–16", "16–64", "64–256", "256–1024", ">1024"]
df["SizeBand"] = pd.cut(df["Size_KiB"], bins=bins, labels=labels, include_lowest=True)
med = df.groupby(["SizeBand", "Type"], observed=False)["ResponseTime_ms"].median().unstack()
ax = med.plot(marker="o", figsize=(9, 4))
ax.set_title("Median Response Time by Request-Size Band")
ax.set_xlabel("Request size band (KiB)"); ax.set_ylabel("Median response time (ms)")
plt.tight_layout(); plt.savefig(OUT, dpi=180)
