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

counts = df["Type"].value_counts().reindex(["Read", "Write"], fill_value=0)
ax = counts.plot(kind="bar")
ax.set_title("Read and Write Request Counts")
ax.set_xlabel("Operation"); ax.set_ylabel("Number of requests")
ax.tick_params(axis="x", rotation=0)
plt.tight_layout(); plt.savefig(OUT, dpi=180)
