"""Consistency checks on Table 5 of PMC10573860 that need no random-number generator.

Run:  python checks.py      (needs numpy and scipy)
"""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
t5 = list(csv.DictReader(open(HERE / "table5.csv", encoding="utf-8")))
t3 = list(csv.DictReader(open(HERE / "table3.csv", encoding="utf-8")))
t6 = {r["Factor"]: r for r in csv.DictReader(open(HERE / "table6.csv", encoding="utf-8"))}
col = lambda name: np.array([float(r[name]) for r in t5])
dec = lambda s: len(s.split(".")[1]) if "." in s else 0

MEANS = {   # Table 6 column -> Table 5 mean column
    "Flow (mm)": "Flow (mm) Mean",
    "3-Day Strength (MPa)": "Strength at 3 Days (MPa) Mean",
    "28-Day Strength (MPa)": "Strength at 28 Days (MPa) Mean",
    "CO2 Emissions (kg/m3)": "CO2 Emissions (kg/m3) Mean",
}
SDS = {
    "Strength at 3 Days (MPa)": ("Strength at 3 Days (MPa) Mean", "Strength at 3 Days (MPa) Standard Deviation"),
    "Strength at 28 Days (MPa)": ("Strength at 28 Days (MPa) Mean", "Strength at 28 Days (MPa) Standard Deviation"),
    "Flow (mm)": ("Flow (mm) Mean", "Flow (mm) Standard Deviation"),
}

# coded design (Table 3) and the full quadratic model of Equation (3)
A, B, C = (np.array([float(r[k]) for r in t3]) for k in "ABC")
X = np.column_stack([np.ones(21), A, B, C, A * A, B * B, C * C, A * B, A * C, B * C])
TERMS = ["Intercept", "A—limestone", "B—clay", "C—slag", "A2", "B2", "C2", "AB", "AC", "BC"]
centre = [i for i, r in enumerate(t5) if r["Runs"] in ("M9", "M10", "M11", "M12", "M13")]

print("1. Table 6 regression coefficients recomputed from the Table 5 means")
print("   (least squares on the coded values of Table 3, all 21 runs)")
tot_ok = tot = 0
for c6, c5 in MEANS.items():
    y = col(c5)
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    r2 = 1 - res @ res / ((y - y.mean()) @ (y - y.mean()))
    ok, worst = 0, 0.0
    for t, b in zip(TERMS, beta):
        s = t6[t][c6]
        ok += abs(round(b, dec(s)) - float(s)) <= 0.5 * 10 ** -dec(s) + 1e-12
        worst = max(worst, abs(b - float(s)))
    tot_ok += ok
    tot += len(TERMS)
    line = (f"   {c6:24s}: {ok} of {len(TERMS)} coefficients equal the printed value at its printed precision, "
            f"all within {worst:.4f}; R2 = {r2:.4f}")
    if t6["R2"][c6]:
        line += f" (Table 6: {t6['R2'][c6]})"
    print(line)
    if t6["Lack of fit"][c6]:
        yc = y[centre]
        ss_pe = ((yc - yc.mean()) ** 2).sum()
        df_pe = len(centre) - 1
        ss_lof = res @ res - ss_pe
        df_lof = (21 - X.shape[1]) - df_pe
        F = (ss_lof / df_lof) / (ss_pe / df_pe)
        print(f"   {'':24s}  lack of fit (pure error from M9-M13): F({df_lof},{df_pe}) = {F:.3f}, "
              f"p = {stats.f.sf(F, df_lof, df_pe):.4f} (Table 6: {t6['Lack of fit'][c6]})")
print(f"   In all, {tot_ok} of {tot} printed coefficients are reproduced from the means.")

print("\n2. The CO2 column recomputed from the mix design (Tables 1, 3 and 4, water-to-binder ratio 0.5)")
mass = np.array([[float(r[k]) for k in ("OPC", "Limestone (A)", "Clay (B)", "Slag (C)")] for r in t3]) / 100
rho = np.array([3.15, 2.60, 2.50, 2.90])       # Table 1, density (g/cm3): cement, limestone, clay, slag
factor = np.array([0.86, 0.008, 0.27, 0.09])   # Table 4, kg CO2 per kg
binder = 1000 / (mass @ (1 / rho) + 0.5)       # kg of binder per m3 of paste (water density 1)
co2 = binder * (mass @ factor)
pub = col("CO2 Emissions (kg/m3) Mean")
same = np.abs(np.round(co2, 2) - pub) < 1e-9
print(f"   {same.sum()} of 21 printed values equal binder content x emission factor rounded to 2 decimals;"
      f" the other {21 - same.sum()} ({', '.join(t5[i]['Runs'] for i in np.where(~same)[0])}) differ by at most "
      f"{np.abs(co2 - pub).max():.4f} (computed {co2[centre[0]]:.4f} vs printed {pub[centre[0]]:.2f} for the centre mix)")

print("\n3. The three Standard Deviation columns")
for name, (cm, cs) in SDS.items():
    m, s = col(cm), col(cs)
    cv = 100 * s / m
    print(f"   {name:26s}: SD {s.min():.2f}-{s.max():.2f} (max/min = {s.max() / s.min():.3f}); "
          f"mean {m.min():.2f}-{m.max():.2f}; Pearson r(SD, mean) = {np.corrcoef(m, s)[0, 1]:+.3f}; "
          f"SD as % of mean {cv.min():.1f}-{cv.max():.1f}")

print("\n4. Centre-point replicates M9-M13 (the same mix five times)")
for name, (cm, cs) in SDS.items():
    m, s = col(cm)[centre], col(cs)[centre]
    print(f"   {name:26s}: means {', '.join(f'{v:.2f}' for v in m)}; SD of these five means {m.std(ddof=1):.2f}; "
          f"the five printed within-run SDs {', '.join(f'{v:.2f}' for v in s)}")

print("\n5. Printed digits of the Mean columns")
for name, (cm, cs) in SDS.items():
    txt = [r[cm] for r in t5]
    ends = [t.split(".")[1] for t in txt]
    print(f"   {name:26s}: {sum(e in ('00', '50') for e in ends)} of 21 means end in .00 or .50")
