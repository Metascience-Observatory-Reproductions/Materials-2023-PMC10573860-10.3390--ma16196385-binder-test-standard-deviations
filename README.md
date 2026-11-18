# Reproducing data in "Low-CO2 Optimization Design of Quaternary Binder Containing Calcined Clay, Slag, and Limestone" with a random number generator

**Summary**

- All 63 cells of the three "Standard Deviation" columns of Table 5 (3-day strength, 28-day
  strength and flow, runs M1–M21) are reproduced exactly, to the two printed decimals, by
  MATLAB's default random stream (`rng('default')`, the Mersenne Twister with seed 5489).
- Each column is a block of 21 uniform draws, scaled to a fixed range. The blocks are
  consecutive in the stream: flow first, then 28-day strength, then 3-day strength, after 21
  earlier draws that do not appear in the paper.
- The paper presents Table 5 as "Test results and CO2 emissions" and says the strength and flow
  values are experimental results. It does not say that any value was simulated.
- The four Mean columns are not reproduced by any indexed generator. The paper's regression
  coefficients (Table 6) follow from these means; the text never refers to the standard
  deviations.

## Paper

Lin R.-S., Liao Y., Han Y., Oh S., Park K.-B., Yang H.-M., Wang X.-Y., Yang B., Meng L.-Y.
"Low-CO2 Optimization Design of Quaternary Binder Containing Calcined Clay, Slag, and
Limestone." *Materials* 2023, 16(19), 6385.
[doi:10.3390/ma16196385](https://doi.org/10.3390/ma16196385) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC10573860). Received 9 August 2023, revised
16 September 2023, accepted 22 September 2023.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

**Table 5**, "Test results and CO2 emissions.", has one row per mix (M1–M21) and seven value
columns: Mean and Standard Deviation of the strength at 3 days (MPa), of the strength at 28 days
(MPa) and of the flow (mm), and the Mean of the CO2 emissions (kg/m3). `table5.csv` transcribes
it from the article XML, with every row and column.

What the paper says about these values:

- Section 3, Experimental Results: "The experimental results (strength, flow) and CO2 emission
  calculation results are summarized in Table 5."
- Section 2.2, Experimental Method, on strength: "For each mixture, three specimens were
  prepared. The average of the measured values for the three specimens was taken as the
  strength value for each group of specimens."
- Section 2.2, on flow: "The flow properties of the slurries were measured based on the
  mini-slump test method." The number of flow measurements per mix is not stated.
- Data Availability Statement: "The data presented in this study are available in the
  respective references."
- Table 5 has no footnote. A search of the article for "simulat", "random", "synthetic", "seed",
  "hypothetical", "illustrat" and "example" finds only a cited study of chloride penetration;
  nothing describes the standard deviations as simulated or illustrative.

## Finding

All three Standard Deviation columns are reproduced, 63 of 63 cells, by these lines run in a
fresh MATLAB session:

```matlab
rng('default')                       % MATLAB's startup state: Mersenne Twister, seed 5489
rand(21,1);                          % 21 earlier draws, not in the paper
sd_flow = 3.335 + 1.668*rand(21,1);  % "Flow (mm)", Standard Deviation, M1-M21
sd_28d  = 0.754 + 0.378*rand(21,1);  % "Strength at 28 Days (MPa)", Standard Deviation
sd_3d   = 0.692 + 0.343*rand(21,1);  % "Strength at 3 Days (MPa)", Standard Deviation
% each column is printed with 2 decimals
```

- **Ranges.** Each column is uniform on a fixed interval: 0.692–1.035 MPa (3 days),
  0.754–1.132 MPa (28 days) and 3.335–5.003 mm (flow). In each column the upper bound is about
  1.5 times the lower bound. The constants are the roundest ones that reproduce every cell; they
  are not unique, and nearby constants reproduce the same printed values.
- **Stream positions.** The three blocks are draws 22–42 (flow), 43–63 (28-day) and 64–84
  (3-day) of one stream, in that order, with no gap between them. That is right to left across
  the table.
- **Independent of the means.** Each standard deviation depends only on its draw, not on the
  mix or its mean. The 28-day standard deviation of M21 (mean 27.41 MPa) is 0.95, and that of
  M1 (mean 50.40 MPa) is 1.04.
- **No disclosure.** The paper does not say that the standard deviations were simulated; it
  describes Table 5 as experimental results.

Run `python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m` (MATLAB or GNU Octave)
to regenerate the three columns and compare them cell by cell. `replay.py` writes
`compare.csv` and ends with:

```
63 of 63 published standard deviations in Table 5 (three columns, M1-M21) reproduced exactly at 2 decimals.
```

## Published vs generated values

Table 5 of the paper, the three Standard Deviation columns. "Published" is the value as printed,
and "generated" is the output of the recipe above rounded to two decimals; `compare.csv` has the
unrounded values and the difference. All 63 pairs are identical.

<table>
  <thead>
    <tr>
      <th rowspan="2">Runs</th>
      <th colspan="2">Strength at 3 Days (MPa), Standard Deviation</th>
      <th colspan="2">Strength at 28 Days (MPa), Standard Deviation</th>
      <th colspan="2">Flow (mm), Standard Deviation</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
      <th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>M1</td><td>0.93</td><td>0.93</td><td>1.04</td><td>1.04</td><td>3.39</td><td>3.39</td></tr>
    <tr><td>M2</td><td>1.00</td><td>1.00</td><td>1.05</td><td>1.05</td><td>4.75</td><td>4.75</td></tr>
    <tr><td>M3</td><td>1.02</td><td>1.02</td><td>0.82</td><td>0.82</td><td>4.89</td><td>4.89</td></tr>
    <tr><td>M4</td><td>0.88</td><td>0.88</td><td>0.94</td><td>0.94</td><td>4.47</td><td>4.47</td></tr>
    <tr><td>M5</td><td>0.74</td><td>0.74</td><td>0.92</td><td>0.92</td><td>4.60</td><td>4.60</td></tr>
    <tr><td>M6</td><td>0.74</td><td>0.74</td><td>1.00</td><td>1.00</td><td>4.57</td><td>4.57</td></tr>
    <tr><td>M7</td><td>0.78</td><td>0.78</td><td>1.02</td><td>1.02</td><td>3.99</td><td>3.99</td></tr>
    <tr><td>M8</td><td>0.98</td><td>0.98</td><td>1.04</td><td>1.04</td><td>4.43</td><td>4.43</td></tr>
    <tr><td>M9</td><td>0.78</td><td>0.78</td><td>0.86</td><td>0.86</td><td>3.62</td><td>3.62</td></tr>
    <tr><td>M10</td><td>0.97</td><td>0.97</td><td>1.01</td><td>1.01</td><td>4.51</td><td>4.51</td></tr>
    <tr><td>M11</td><td>0.78</td><td>0.78</td><td>1.00</td><td>1.00</td><td>3.39</td><td>3.39</td></tr>
    <tr><td>M12</td><td>1.01</td><td>1.01</td><td>0.82</td><td>0.82</td><td>3.80</td><td>3.80</td></tr>
    <tr><td>M13</td><td>0.81</td><td>0.81</td><td>0.80</td><td>0.80</td><td>3.41</td><td>3.41</td></tr>
    <tr><td>M14</td><td>0.76</td><td>0.76</td><td>0.94</td><td>0.94</td><td>3.50</td><td>3.50</td></tr>
    <tr><td>M15</td><td>0.78</td><td>0.78</td><td>1.12</td><td>1.12</td><td>4.71</td><td>4.71</td></tr>
    <tr><td>M16</td><td>0.90</td><td>0.90</td><td>0.88</td><td>0.88</td><td>4.49</td><td>4.49</td></tr>
    <tr><td>M17</td><td>0.85</td><td>0.85</td><td>0.98</td><td>0.98</td><td>3.86</td><td>3.86</td></tr>
    <tr><td>M18</td><td>0.81</td><td>0.81</td><td>0.84</td><td>0.84</td><td>4.92</td><td>4.92</td></tr>
    <tr><td>M19</td><td>0.98</td><td>0.98</td><td>1.04</td><td>1.04</td><td>3.39</td><td>3.39</td></tr>
    <tr><td>M20</td><td>0.89</td><td>0.89</td><td>0.85</td><td>0.85</td><td>4.07</td><td>4.07</td></tr>
    <tr><td>M21</td><td>0.88</td><td>0.88</td><td>0.95</td><td>0.95</td><td>3.97</td><td>3.97</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **The means are consistent with the rest of the paper.** Least squares on the coded design
   of Table 3 and the 21 means of Table 5 gives the Table 6 coefficients: 28 of the 40 printed
   coefficients exactly, and every one within 0.007. The lack-of-fit p-values, with pure error
   from the five centre-point runs M9–M13, are 0.1079, 0.1385 and 0.1823 for flow, 3-day and
   28-day strength (Table 6: 0.1081, 0.1399, 0.1836). The standard deviations enter none of
   these.
2. **R² values.** The recomputed R² is 0.9755 for flow and 0.9510 for 3-day strength; Table 6
   prints 0.95 for flow and 0.98 for 3-day strength, as if the two were swapped. 28-day strength
   gives 0.9800 (Table 6: 0.975).
3. **The CO2 column is a calculation.** Binder content per m³ of paste (densities from Table 1,
   water-to-binder ratio 0.5) times the emission factors of Table 4 gives 16 of the 21 printed
   values to two decimals; the five centre-point runs differ by 0.0054 (771.6246 against 771.63).
4. **The standard deviations do not scale with the means.** Pearson r between standard
   deviation and mean is +0.205 (3-day), +0.114 (28-day) and +0.006 (flow). As a percentage of
   the mean, the standard deviation runs from 3.2 to 6.0% (3-day), 1.7 to 3.5% (28-day) and 1.4
   to 2.9% (flow).
5. **Centre-point replicates.** M9–M13 are the same mix. The standard deviation of their five
   means is 0.69 MPa (3-day), 0.75 MPa (28-day) and 3.33 mm (flow), close to the printed
   within-run standard deviations (0.78–1.01 MPa, 0.80–1.01 MPa and 3.39–4.51 mm).
6. **Printed digits.** 17 of the 21 flow means end in .00 or .50, against 1 of 21 and 0 of 21
   for the strength means.

## Not explained

- **The four Mean columns.** No indexed generator and seed reproduces them at any offset
  (`rngdetect screen` of `table5.csv`, saved in `screen/`: of the seven columns, only the three
  Standard Deviation columns are matched). Observations 1 and 3 show they are consistent with
  the paper's regression and its CO2 calculation.
- **The 21 earlier draws.** Draws 1–21 of the stream match no value in the paper (the original
  screen tested all 24 columns of 8 or more values in the article's 12 tables). Table 5
  prints a Mean but no Standard Deviation for CO2 emissions, the column to the left of which the
  blocks would continue; whether these draws were made for that column, or for something else in
  the same session, cannot be told from the paper.
- **The constants.** The scale constants (for example 3.335 and 1.668 for flow) have no evident
  round form, and they are not tied to any mean or other value printed in the paper.

## Open checks

- Ask the authors and the journal for the individual specimen strengths and flow readings
  behind Table 5.
- A later paper by some of the same authors, *Optimum design of the quaternary composite binder
  considering strength, cost, and electrical resistivity* (Han, Lin et al., *Case Studies in
  Construction Materials*, 2023), studies the same cement–limestone–clay–slag system. It was not
  downloaded or compared here; check whether it reports the same mixes and standard deviations.
- Check whether the R² values of flow and 3-day strength in Table 6 are transposed
  (observation 2).

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

## Technical notes

- MATLAB's `rand` in a fresh session (or after `rng('default')`) is MT19937 seeded with 5489.
  Each double uses two 32-bit outputs, exactly as NumPy's legacy
  `RandomState(5489).random_sample()`, so `replay.py` reproduces MATLAB's values bit for bit.
- Stream positions in the "Generator details" section below are 0-based: positions 21–41, 42–62
  and 63–83 are draws 22–42, 43–63 and 64–84 above.
- GNU Octave cannot set MATLAB's default state with `rng('default')`; `replay.m` loads it from
  `mt19937_seed5489_state.txt` (624 state words of `RandomState(5489)` and a final position word
  1). Its first two draws are 0.8147 and 0.9058.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 5, column 'Standard Deviation' | `np.random.seed(5489)`, then `0.692 + 0.343 * np.random.random_sample(84)` | `rng('default')`, then `0.692 + 0.343 * rand(84, 1)` | 63–83 | 21 of 21 |
| F1B2 | Table 5, column 'Standard Deviation' | `np.random.seed(5489)`, then `0.754 + 0.378 * np.random.random_sample(63)` | `rng('default')`, then `0.754 + 0.378 * rand(63, 1)` | 42–62 | 21 of 21 |
| F1B3 | Table 5, column 'Standard Deviation' | `np.random.seed(5489)`, then `3.335 + 1.668 * np.random.random_sample(42)` | `rng('default')`, then `3.335 + 1.668 * rand(42, 1)` | 21–41 | 21 of 21 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `table5.csv` | Table 5 as published (all 21 runs, all seven value columns) |
| `table3.csv` | Table 3, the coded design and mass fractions, used by `checks.py` |
| `table6.csv` | Table 6, the regression coefficients, lack-of-fit p-values and R², used by `checks.py` |
| `replay.py` | regenerates the three Standard Deviation columns with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m` | the same recipe in MATLAB / GNU Octave |
| `mt19937_seed5489_state.txt` | MATLAB's default generator state, for Octave |
| `checks.py` | consistency checks that need no generator (regression, CO2 calculation, SD patterns) |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `screen/` | output of `rngdetect screen` on `table5.csv` |
| `requirements.txt` | Python packages |
| `sources/` | downloaded material for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |
| `additional_checks/second_reproduction/` | an independent second reproduction of the same 63 cells (its own `README.md`, `replay.py`, `replay.m`, `checks.py`), started from the PMC PDF screen. It adds a window scan of the first 3,000 draws (only the three SD stretches fit), the constant-coefficient-of-variation alternative, a check of reference 6, and a screen of all 12 tables (`screen/`, only the three SD columns match) |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research was supported by the Yunnan Fundamental Research Projects (grant No. 202201BE070001-010 and 202301AU070182) and by the National Research Foundation of Korea (NRF) grant funded by the Korean government (MSIT) (No. RS-2023-00208720 and No. 2022R1F1A1073440). This work was also supported by the Nuclear Safety Research Program through the Korea Foundation Of Nuclear Safety (KoFONS) using the financial resources granted by the Nuclear Safety and Security Commission (NSSC) of the Republic of Korea (No. 1075001384)."
