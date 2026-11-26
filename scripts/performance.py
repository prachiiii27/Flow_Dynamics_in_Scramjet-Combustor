"""Task 3: mixing efficiency and total-pressure loss on the seven vertical lines.

Uses the Fluent surface-integral reports in data/fluent_exports.
Run from the repository root:  python scripts/performance.py
"""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fluent_io import read_srp

OUT = Path(__file__).resolve().parent.parent / "figures" / "generated"
OUT.mkdir(parents=True, exist_ok=True)

lines = ["l1", "l2", "l3", "l4", "l5", "l6", "l7"]
x = np.array([80, 100, 125, 150, 200, 250, 290])          # line positions, mm

# Mixing efficiency = flow of reacting fuel Y_R / flow of fuel Y_F (non-reacting case)
yr = read_srp("c2h4_nonreacting_yr_flow.srp")
yf = read_srp("c2h4_nonreacting_fuel_flow.srp")
eta_m = np.array([abs(yr[l]) / abs(yf[l]) for l in lines]) * 100

# Total-pressure loss  Pi = 1 - p0(x) / p0(inlet)
p0_nr = read_srp("c2h4_nonreacting_p0_lines.srp")
p0_e = read_srp("c2h4_runE_p0_lines.srp")
pi_nr = np.array([1 - p0_nr[l] / 782000.0 for l in lines]) * 100          # set inlet p0
pi_e = np.array([1 - p0_e[l] / p0_e["inlet_air"] for l in lines]) * 100   # computed inlet p0

print(" x(mm)  eta_m(%)  Pi_NR(%)  Pi_E(%)")
for i in range(7):
    print(f"{x[i]:5d}  {min(eta_m[i],100):7.1f}  {pi_nr[i]:7.1f}  {pi_e[i]:7.1f}")

fig, ax = plt.subplots(1, 2, figsize=(9, 3.3))
ax[0].plot(x, np.minimum(eta_m, 100), "o-", color="#0e5a6e")
ax[0].set_ylabel("Mixing efficiency $\\eta_m$ (%)")
ax[0].set_ylim(0, 105)
ax[1].plot(x, pi_nr, "o--", color="0.4", label="Non-reacting")
ax[1].plot(x, pi_e, "s-", color="#c0392b", label="Run E (reacting)")
ax[1].set_ylabel("Total-pressure loss $\\Pi$ (%)")
ax[1].legend(fontsize=8, frameon=False)
for a in ax:
    a.set_xlabel("x (mm)")
    a.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(OUT / "performance.png", dpi=200)
print("saved", OUT / "performance.png")
