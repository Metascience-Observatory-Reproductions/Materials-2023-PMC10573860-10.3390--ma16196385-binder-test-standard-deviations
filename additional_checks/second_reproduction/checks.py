"""Consistency checks for Table 5 (no detector needed; NumPy only)."""
from pathlib import Path
import csv
import re

import numpy as np

HERE = Path(__file__).resolve().parent
NAME = 'Materials-2023-PMC10573860-10.3390--ma16196385-quaternary-binder-strength-sd'
rows = list(csv.DictReader(open(HERE / f'{NAME}.csv', encoding='utf-8')))
col = lambda k: np.array([float(r[k]) for r in rows])
M3, S3 = col('Strength at 3 Days (MPa) Mean'), col('Strength at 3 Days (MPa) Standard Deviation')
M28, S28 = col('Strength at 28 Days (MPa) Mean'), col('Strength at 28 Days (MPa) Standard Deviation')
MF, SF = col('Flow (mm) Mean'), col('Flow (mm) Standard Deviation')
CO2 = col('CO2 Emissions (kg/m3) Mean')
PAIRS = [('3-day strength', M3, S3), ('28-day strength', M28, S28), ('flow', MF, SF)]

print('1. Ranges of the three "Standard Deviation" columns (21 runs each)')
for n, m, s in PAIRS:
    print(f'   {n}: SD {s.min():.2f}-{s.max():.2f} (mean {s.mean():.3f}); mean column {m.min():.2f}-{m.max():.2f}')

print('\n2. Do the SDs scale with the means they belong to?')
for n, m, s in PAIRS:
    cv = s / m
    print(f'   {n}: corr(SD, mean) = {np.corrcoef(s, m)[0, 1]:.2f}; SD/mean from {cv.min():.4f} to {cv.max():.4f}'
          f' (a factor of {cv.max() / cv.min():.1f})')

print('\n3. Centre-point runs M9-M13 (identical mixture): spread of the means vs SD/sqrt(3)')
for n, m, s in PAIRS:
    print(f'   {n}: SD of the five means = {m[8:13].std(ddof=1):.2f}; mean printed SD / sqrt(3) = {s[8:13].mean() / np.sqrt(3):.2f}')

print('\n4. Table 6 coefficients vs a least-squares quadratic fit to the Table 5 means (coded factors, Table 3)')
d3 = list(csv.DictReader(open(HERE / 'table3_design.csv', encoding='utf-8')))
A, B, C = (np.array([float(r[k]) for r in d3]) for k in 'ABC')
D = np.column_stack([np.ones(21), A, B, C, A**2, B**2, C**2, A * B, A * C, B * C])
TABLE6 = {   # as printed (Table 6): intercept, A, B, C, A2, B2, C2, AB, AC, BC
    'flow': (MF, [213.82, 1.75, -31.50, -10.28, -5.39, -4.39, 3.47, -5.18, -3.13, -0.6303], 0.95),
    '3-day strength': (M3, [20.55, -0.8023, -2.51, -2.98, -0.6315, -1.45, 0.3462, 0.6547, 0.1745, 1.08], 0.98),
    '28-day strength': (M28, [44.05, -2.62, -2.64, -4.91, -0.6679, -0.9604, -0.1966, 0.3993, -2.37, -1.45], 0.975),
    'CO2': (CO2, [771.62, -54.26, -78.48, -142.45, 0.2215, 0.7804, 0.7006, 0.8564, 0.8391, 1.80], None),
}
fit_r2 = {}
for n, (y, printed, r2) in TABLE6.items():
    co = np.linalg.lstsq(D, y, rcond=None)[0]
    fit_r2[n] = 1 - ((y - D @ co) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    print(f'   {n}: max |printed - fitted| = {np.abs(np.array(printed) - co).max():.3f}; fitted R2 = {fit_r2[n]:.4f}')
print('   Table 6 prints R2 = 0.95 (Flow), 0.98 (3-Day), 0.975 (28-Day); the fitted values are'
      f' {fit_r2["flow"]:.4f} (flow), {fit_r2["3-day strength"]:.4f} (3-day), {fit_r2["28-day strength"]:.4f} (28-day),'
      ' i.e. the printed R2 row matches in the order 3-day, 28-day, flow, not the column headings.')
print('   The regressions use only the Mean columns; no SD column enters Table 6.')

# ---- stream-based checks (NumPy RandomState, seed 5489) ------------------------------------------
u = np.random.RandomState(5489).random_sample(3000)
OFFSET = {'3-day strength': 63, '28-day strength': 42, 'flow': 21}

print('\n5. Is the match specific to the stream position? Affine fit SD = a + b*u of every 21-draw window of the'
      ' first 3000 draws (seed 5489)')
for n, m, s in PAIRS:
    res = []
    for s0 in range(0, 3000 - 21):
        w = u[s0:s0 + 21]
        Dw = np.column_stack([np.ones(21), w])
        co = np.linalg.lstsq(Dw, s, rcond=None)[0]
        res.append(np.abs(Dw @ co - s).max())
    res = np.array(res)
    hits = np.flatnonzero(res <= 0.005)
    others = np.delete(res, OFFSET[n])
    print(f'   {n}: windows with max residual <= 0.005: {hits.tolist()} (of {len(res)});'
          f' best other window has max residual {others.min():.3f}')

print('\n6. How rounded are the fitted maps a + b*u? Pairs (a, b) on a grid for which all 21 printed values are'
      ' within half a unit of the last digit')
for n, m, s in PAIRS:
    w = u[OFFSET[n]:OFFSET[n] + 21]
    out = []
    for dec in (1, 2, 3):
        step, cnt = 10.0 ** -dec, 0
        for b in np.arange(step, 4.0 + 1e-9, step):
            lo, hi = (s - b * w).max() - 0.005, (s - b * w).min() + 0.005
            if lo <= hi + 1e-12:
                cnt += int(np.floor(hi / step + 1e-9) - np.ceil(lo / step - 1e-9) + 1)
        out.append(f'{dec} decimals: {cnt}')
    print(f'   {n}: ' + '; '.join(out))

print('\n7. Alternative form SD = mean * (a + b*u) (a constant coefficient of variation plus noise)')
for n, m, s in PAIRS:
    w = u[OFFSET[n]:OFFSET[n] + 21]
    Dw = np.column_stack([m, m * w])
    co = np.linalg.lstsq(Dw, s, rcond=None)[0]
    print(f'   {n}: best least-squares fit leaves a max residual of {np.abs(Dw @ co - s).max():.3f}'
          ' (printed precision 0.005)')

print('\n8. Earlier version: Lin et al. 2019 (reference 6 of the paper; sources/lin2019, if downloaded)')
p = HERE / 'sources' / 'lin2019' / 'PMC6385040.1.xml'
if p.exists():
    t = re.sub(r'<[^>]+>', ' ', p.read_text(encoding='utf-8'))
    print(f'   occurrences of "standard deviation": {len(re.findall("tandard deviation", t))};'
          f' occurrences of "Box": {len(re.findall("Box", t))};'
          f' contains Table 5 values "25.55" or "247.50": {("25.55" in t) or ("247.50" in t)}')
else:
    print('   not downloaded (optional)')

print('\n9. Other columns of Table 5 and Table 3 against every 21-draw window of the first 3000 draws (affine fit,'
      ' max residual <= 0.75 of the printed rounding step)')
def scan(name, text_col):
    v = np.array([float(x) for x in text_col])
    step = 10.0 ** -max((len(x.split('.')[1]) if '.' in x else 0) for x in text_col)
    if np.ptp(v) == 0:
        return f'   {name}: constant column, skipped'
    k = len(v)
    hits = []
    for s0 in range(0, 3000 - k):
        Dw = np.column_stack([np.ones(k), u[s0:s0 + k]])
        co = np.linalg.lstsq(Dw, v, rcond=None)[0]
        if co[1] > 0 and np.abs(Dw @ co - v).max() <= 0.75 * step:
            hits.append(s0)
    return f'   {name}: windows fitting: {hits}'
for k in rows[0]:
    if k != 'Runs':
        print(scan(f'Table 5 / {k}', [r[k] for r in rows]))
for k in d3[0]:
    if k not in ('Runs', 'A', 'B', 'C'):
        print(scan(f'Table 3 / {k}', [r[k] for r in d3]))
