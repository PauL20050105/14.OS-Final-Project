import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
import sys

CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("CAM-01-SRV-lvm0.csv")
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("chart6.png")
COLS = ["Timestamp", "Hostname", "DiskNumber", "Type", "Offset", "Size", "ResponseTime"]
df = pd.read_csv(CSV, header=None, names=COLS)

prev_start = df["Offset"].iloc[:-1].to_numpy()
prev_end = prev_start + df["Size"].iloc[:-1].to_numpy()
next_start = df["Offset"].iloc[1:].to_numpy()
gap = next_start - prev_end

categories = {
    "Backward jump": int((next_start < prev_start).sum()),
    "Overlap": int(((next_start >= prev_start) & (next_start < prev_end)).sum()),
    "Contiguous": int((next_start == prev_end).sum()),
    "Forward gap <= 4 KiB": int(((gap > 0) & (gap <= 4096)).sum()),
    "Forward gap > 4 KiB": int((gap > 4096).sum()),
}
total = sum(categories.values())
fig, ax = plt.subplots(figsize=(10, 4.8))
bars = ax.bar(list(categories), list(categories.values()))
ax.set_title("Consecutive Request Offset-Transition Categories")
ax.set_ylabel("Consecutive request pairs")
ax.tick_params(axis="x", rotation=18)
for bar, value in zip(bars, categories.values()):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
            f"{value/total*100:.1f}%", ha="center", va="bottom", fontsize=9)
fig.tight_layout()
plt.savefig(OUT, dpi=180, bbox_inches="tight")
