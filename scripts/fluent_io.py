"""Small readers for ANSYS Fluent export files (.xy plots and .srp surface-integral reports)."""
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parent.parent / "data" / "fluent_exports"


def read_xy(name):
    """Return (x in mm, value) from a Fluent XY-plot export, sorted by x."""
    rows = [l.split() for l in open(DATA / name) if l[:1] in "-0123456789"]
    d = np.array(rows, float)
    d = d[d[:, 0].argsort()]
    return d[:, 0] * 1e3, d[:, 1]


def read_srp(name):
    """Return {surface: value} from a Fluent surface-integral report (.srp)."""
    out = {}
    for line in open(DATA / name):
        p = line.split()
        if len(p) == 2:
            try:
                out[p[0]] = float(p[1])
            except ValueError:
                pass
    return out
