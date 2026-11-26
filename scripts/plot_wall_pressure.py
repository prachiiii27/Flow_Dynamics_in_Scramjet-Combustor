"""Lower-wall pressure plots: air only, C2H4 non-reacting, Run B (no flame) and Run E (reacting).

Run from the repository root:  python scripts/plot_wall_pressure.py
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fluent_io import read_xy

OUT = Path(__file__).resolve().parent.parent / "figures" / "generated"
OUT.mkdir(parents=True, exist_ok=True)

cases = [
    ("air_wall_pressure.xy", "Air only", "0.55", "--"),
    ("c2h4_nonreacting_wall_pressure.xy", "C$_2$H$_4$ non-reacting", "#0e5a6e", "-"),
    ("c2h4_runB_wall_pressure.xy", "Run B (T$_0$ 1500 K, no flame)", "#e08a1e", ":"),
    ("c2h4_runE_wall_pressure.xy", "Run E (20 % H$_2$ pilot, reacting)", "#c0392b", "-"),
]
fig, ax = plt.subplots(figsize=(8, 3.4))
ax.axvspan(35, 67, color="0.9", zorder=0)
ax.text(51, 2.05, "strut", ha="center", color="0.4", fontsize=9)
for f, lab, c, ls in cases:
    x, p = read_xy(f)
    m = (x >= 60) & (x <= 290)
    print(f"{lab:38s} peak {p.max()/1e5:.2f} bar, mean 60-290 mm {p[m].mean()/1e5:.2f} bar")
    ax.plot(x, p / 1e5, ls, color=c, lw=1.8, label=lab)
ax.set_xlim(-42, 298)
ax.set_xlabel("x (mm)")
ax.set_ylabel("Lower-wall pressure (bar)")
ax.grid(alpha=0.3)
ax.legend(fontsize=8, frameon=False, loc="lower right")
fig.tight_layout()
fig.savefig(OUT / "wall_pressure_c2h4.png", dpi=200)
print("saved", OUT / "wall_pressure_c2h4.png")
