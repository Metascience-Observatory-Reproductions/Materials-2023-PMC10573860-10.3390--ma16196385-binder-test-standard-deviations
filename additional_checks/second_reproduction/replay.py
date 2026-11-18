"""Regenerate the three 'Standard Deviation' columns of Table 5 with NumPy only.

One program, seeded once: MATLAB's default stream (Mersenne Twister, seed 5489), 84 uniform draws.
Draws 0-20 are not used by any column of the table; draws 21-41, 42-62 and 63-83 (0-based) are the
Flow, 28-day and 3-day standard deviations, run M1..M21 in order (this is columns 2-4 of rand(21, 4)).

Writes compare.csv; exits non-zero unless every one of the 63 cells equals the printed value.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TABLE = HERE / 'Materials-2023-PMC10573860-10.3390--ma16196385-quaternary-binder-strength-sd.csv'

u = np.random.RandomState(5489).random_sample(84)   # MATLAB: rng('default'); rand(84, 1)

# column of the CSV -> (first draw, offset a, scale b): value = a + b * u
RECIPE = {
    'Flow (mm) Standard Deviation': (21, 3.335, 1.668),
    'Strength at 28 Days (MPa) Standard Deviation': (42, 0.754, 0.378),
    'Strength at 3 Days (MPa) Standard Deviation': (63, 0.692, 0.343),
}

rows = list(csv.DictReader(open(TABLE, encoding='utf-8')))
assert len(rows) == 21
out = [{'Runs': r['Runs']} for r in rows]
ok = n = 0
for col, (start, a, b) in RECIPE.items():
    gen = a + b * u[start:start + 21]
    n_col = 0
    for i, r in enumerate(rows):
        text = r[col]
        pub = float(text)
        dec = len(text.split('.')[1])               # printed decimals (2)
        tol = 0.5 * 10 ** -dec + 1e-9                # half the printed rounding step
        d = pub - float(gen[i])
        hit = abs(d) <= tol
        n_col += hit
        out[i][f'{col}_published'] = text
        out[i][f'{col}_generated'] = repr(float(gen[i]))
        out[i][f'{col}_diff'] = '0' if d == 0 else f'{d:.2e}'
    ok += n_col
    n += len(rows)
    print(f'{col}: draws {start}-{start + 20}, {a} + {b} * u: {n_col} of {len(rows)} cells reproduced at the printed 2 decimals')

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator='\n')
    w.writeheader()
    w.writerows(out)
print(f'\n{ok} of {n} claimed values reproduced.')
sys.exit(0 if ok == n else 1)
