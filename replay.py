"""Regenerate the three "Standard Deviation" columns of Table 5 in PMC10573860 from MATLAB's
default random stream.

Paper: Lin R.-S., et al. "Low-CO2 Optimization Design of Quaternary Binder Containing Calcined
Clay, Slag, and Limestone." Materials 2023, 16(19), 6385. https://doi.org/10.3390/ma16196385

MATLAB's `rand` in a fresh session (or after `rng('default')`) is the Mersenne Twister seeded
with 5489, and it builds each double exactly as NumPy's legacy `RandomState.random_sample` does.
So `np.random.RandomState(5489).random_sample()` gives the same doubles as MATLAB's `rand`.
`replay.m` is the MATLAB / GNU Octave version.

Run:  python replay.py      (needs only numpy; exits non-zero if any cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- the generating recipe: one stream, seeded once, drawn in order ----------------------
rs = np.random.RandomState(5489)              # MATLAB: rng('default')  (or a fresh session)
rs.random_sample(21)                          # MATLAB: rand(21,1)  -- 21 earlier draws, not in the paper
sd_flow = 3.335 + 1.668 * rs.random_sample(21)    # draws 22-42: "Flow (mm)" SD
sd_28d = 0.754 + 0.378 * rs.random_sample(21)     # draws 43-63: "Strength at 28 Days (MPa)" SD
sd_3d = 0.692 + 0.343 * rs.random_sample(21)      # draws 64-84: "Strength at 3 Days (MPa)" SD
# each column is then printed with 2 decimals

# --- compare with the published table (in the table's own column order) -----------------
rows = list(csv.DictReader(open(HERE / "table5.csv", encoding="utf-8")))
cols = {
    "Strength at 3 Days (MPa) Standard Deviation": ("sd_3d", sd_3d),
    "Strength at 28 Days (MPa) Standard Deviation": ("sd_28d", sd_28d),
    "Flow (mm) Standard Deviation": ("sd_flow", sd_flow),
}

out, n_ok, n = [], 0, 0
for i, r in enumerate(rows):
    row = {"Runs": r["Runs"]}
    for col, (key, g) in cols.items():
        p = float(r[col])
        ok = abs(float(f"{g[i]:.2f}") - p) < 1e-9
        n_ok += ok
        n += 1
        row[f"{key}_published"] = r[col]
        row[f"{key}_generated"] = repr(float(g[i]))
        row[f"{key}_diff"] = sci(p - g[i])
        if not ok:
            print(f"MISMATCH {r['Runs']} {col}: published {r[col]}, generated {g[i]!r}")
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"{'Run':>4} | {'3-day SD (pub / gen)':>20} | {'28-day SD (pub / gen)':>21} | {'flow SD (pub / gen)':>19}")
print("-" * 74)
for r in out:
    g2 = {k: f"{float(r[k + '_generated']):.2f}" for k, _ in cols.values()}
    print(f"{r['Runs']:>4} | {r['sd_3d_published']:>9} {g2['sd_3d']:>10} | "
          f"{r['sd_28d_published']:>10} {g2['sd_28d']:>10} | "
          f"{r['sd_flow_published']:>9} {g2['sd_flow']:>9}")
print(f"\n{n_ok} of {n} published standard deviations in Table 5 (three columns, M1-M21) reproduced exactly at 2 decimals.")
sys.exit(0 if n_ok == n else 1)
