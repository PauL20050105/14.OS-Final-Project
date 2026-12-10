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

from datetime import datetime, timezone
# Windows FILETIME: 100-nanosecond intervals since 1601-01-01 UTC
df["TimeUTC"] = pd.to_datetime(
    df["Timestamp"] / 10_000_000 - 11644473600, unit="s", utc=True
)
hourly = df.set_index("TimeUTC").groupby("Type").resample("1h").size().unstack(0).fillna(0)
ax = hourly.plot(figsize=(11, 4))
ax.set_title("Hourly I/O Workload Intensity")
ax.set_xlabel("Time (UTC)"); ax.set_ylabel("Requests per hour")
plt.tight_layout(); plt.savefig(OUT, dpi=180)
