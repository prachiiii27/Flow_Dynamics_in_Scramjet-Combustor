"""Takeno flame index cross-check for Run E from exported Fluent cell data.

FI = grad(Y_C2H4) . grad(Y_O2) / (|grad Y_C2H4| |grad Y_O2|)
+1 = premixed, -1 = non-premixed; shown only where heat release > 1 % of its maximum.

Run from the repository root:  python scripts/takeno_flame_index.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.interpolate import griddata

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "figures" / "generated"
OUT.mkdir(parents=True, exist_ok=True)

d = pd.read_csv(ROOT / "data" / "runE_cell_data.csv", skipinitialspace=True)
d = d[d["x-coordinate"] > 0.05]                       # region behind the strut tip
x, y = d["x-coordinate"].values, d["y-coordinate"].values

h = 2.5e-4                                            # 0.25 mm interpolation grid
X, Y = np.meshgrid(np.arange(0.05, 0.2976, h), np.arange(0, 0.0626, h))
grid = lambda v: griddata((x, y), v, (X, Y), method="linear")
F, O, Q = grid(d["c2h4"].values), grid(d["o2"].values), grid(d["heat-of-reaction"].values)

Fy, Fx = np.gradient(F, h)
Oy, Ox = np.gradient(O, h)
norm = np.hypot(Fx, Fy) * np.hypot(Ox, Oy)
FI = (Fx * Ox + Fy * Oy) / np.where(norm > 0, norm, np.nan)

flame = Q > 0.01 * np.nanmax(Q)
w = np.where(flame & np.isfinite(FI), Q, 0)
premixed = (w * (FI > 0)).sum() / w.sum() * 100
print(f"Heat release: premixed {premixed:.1f} %, non-premixed {100 - premixed:.1f} %")

fig, ax = plt.subplots(figsize=(10, 2.8), constrained_layout=True)
ax.pcolormesh(X * 1e3, Y * 1e3, np.where(np.isfinite(Q), 0, np.nan), cmap="Greys", vmin=0, vmax=4, shading="auto")
c = ax.pcolormesh(X * 1e3, Y * 1e3, np.where(flame, FI, np.nan), cmap="RdBu_r", vmin=-1, vmax=1, shading="auto")
fig.colorbar(c, ax=ax, label="Takeno FI", ticks=[-1, 0, 1])
ax.set_aspect("equal")
ax.set_xlabel("x (mm)")
ax.set_ylabel("y (mm)")
fig.savefig(OUT / "takeno_flame_index.png", dpi=200)
print("saved", OUT / "takeno_flame_index.png")
