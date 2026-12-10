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
for op in ["Read", "Write"]:
    vals = df.loc[df.Type == op, "Size_KiB"]
    vals = vals[vals > 0]
    ax.hist(vals, bins=60, alpha=0.55, label=op, log=True)
ax.set_xscale("log"); ax.set_title("Request Size Distribution by Operation")
ax.set_xlabel("Request size (KiB, log scale)"); ax.set_ylabel("Frequency (log scale)")
ax.legend(); plt.tight_layout(); plt.savefig(OUT, dpi=180)
