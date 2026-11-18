# Reproducing data in "Low-CO2 Optimization Design of Quaternary Binder Containing Calcined Clay, Slag, and Limestone" with a random number generator

**Summary**

- The three "Standard Deviation" columns of Table 5 (3-day strength, 28-day strength, flow; 21 runs each, 63 cells) are reproduced exactly, at their printed two decimals, by uniform draws from MATLAB's default stream (Mersenne Twister, seed 5489), mapped as `a + b * u`.
- The three columns are consecutive stretches of one stream (draws 63-83, 42-62, 21-41, counting from 0). In table order they are the last, middle and first of the three; the first 21 draws are not used by any column.
- The paper presents Table 5 as "Test results" of experiments with three specimens per mixture. We found no statement that any value was simulated, generated or randomised.
- The Mean columns, the CO2 column and the other tables do not match this stream (checks 9 and `screen/`). The SDs are unrelated to the means they sit next to, and the regressions in Table 6 use only the means.

## Paper

Run-Sheng Lin, Yongpang Liao, Yi Han, Seokhoon Oh, Ki-Bong Park, Hyun-Min Yang, Xiao-Yong Wang, Bo Yang, Li-Yi Meng. "Low-CO2 Optimization Design of Quaternary Binder Containing Calcined Clay, Slag, and Limestone." *Materials* 2023, 16(19), 6385. DOI: [10.3390/ma16196385](https://doi.org/10.3390/ma16196385). Europe PMC: [PMC10573860](https://europepmc.org/article/MED/37834521).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 5, "Test results and CO2 emissions", lists for 21 cement-paste mixtures M1-M21 (a Box-Behnken design of limestone, calcined clay and slag replacing cement, Table 3) a mean and a "Standard Deviation" for 3-day strength, 28-day strength and flow, and a mean CO2 emission. What the paper says about it:

- Results (section 3): "The experimental results (strength, flow) and CO2 emission calculation results are summarized in Table 5."
- Methods (2.2 Experimental Method): "For each mixture, three specimens were prepared. The average of the measured values for the three specimens was taken as the strength value for each group of specimens."
- Data Availability Statement: "The data presented in this study are available in the respective references."
- The only other mention of a standard deviation is for Table 1: "The standard deviation for the XRF analysis results in Table 1 is 0.01%." The paper does not say how the Table 5 SDs were computed, nor how many specimens went into the flow SDs.

## Finding

The 63 SD cells equal the following draws (one stream, seeded once; `u` is the stream, indexed from 0):

```matlab
rng('default')                    % Mersenne Twister, seed 5489
R = rand(21, 4);                  % column-major: draws 0-20, 21-41, 42-62, 63-83
flow_sd = 3.335 + 1.668 * R(:,2); % Flow (mm) Standard Deviation, runs M1..M21
sd28    = 0.754 + 0.378 * R(:,3); % Strength at 28 Days (MPa) Standard Deviation
sd3     = 0.692 + 0.343 * R(:,4); % Strength at 3 Days (MPa) Standard Deviation
% printed value = round(generated, 2)
```

- **Ranges.** The generated values are uniform on [0.692, 1.035) (3-day), [0.754, 1.132) (28-day) and [3.335, 5.003) (flow). The printed SDs span 0.74-1.02, 0.80-1.12 and 3.39-4.92 (check 1).
- **Order.** Run M*i* takes the *i*-th draw of each stretch. The stretches are not in table order: flow comes first in the stream, then 28-day, then 3-day, which is what columns 2-4 of a 21-by-4 `rand` matrix would give. Draws 0-20 (the first column of that matrix) match nothing in the paper.
- **The maps are fitted, not given.** The paper states no range for these SDs, so `a` and `b` were recovered from the data. Several three-decimal pairs work for the 3-day (11) and flow (10) columns and exactly one for the 28-day column; no pair with one or two decimals does (check 6). The pairs in the recipe are the roundest the screen found.
- **Specificity.** Of the 2,979 possible 21-draw windows in the first 3,000 draws, only the stretches above fit each column to within the printed precision; the next best window leaves a residual of 0.115 or more (check 5). The screen put the chance of each match at about 10^-15, 10^-15 and 10^-30 (`screen/`).
- **Unlike measured SDs.** A standard deviation of three specimens usually grows with the mean; here the correlation of SD with mean is 0.21, 0.11 and 0.01 (check 2), and SD/mean varies about two-fold in each column.
- **Not stated in the paper.** The paper does not say the SDs, or any other value, were simulated or generated; it names Design Expert as its optimisation software and no random-number program.

Run `python replay.py`; it prints

```
63 of 63 claimed values reproduced.
```

`replay.m` does the same in MATLAB or GNU Octave and ends with `63 of 63 claimed values reproduced in MATLAB/Octave.`

## Published vs generated values

Generated values are rounded to two decimals as printed; `compare.csv` has the unrounded values and the differences (all within 0.005).

<table>
<tr><th rowspan="2">Runs</th><th colspan="2">Strength at 3 Days (MPa)<br>Standard Deviation</th><th colspan="2">Strength at 28 Days (MPa)<br>Standard Deviation</th><th colspan="2">Flow (mm)<br>Standard Deviation</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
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
</table>

## Supporting observations (`python checks.py`)

1. The printed SDs are narrow ranges: 0.74-1.02 and 0.80-1.12 MPa against means of 14.63-27.21 and 27.41-50.40 MPa; 3.39-4.92 mm against flows of 160-253 mm.
2. Correlation of SD with its mean: 0.21 (3-day), 0.11 (28-day), 0.01 (flow). SD/mean spans 0.0324-0.0602, 0.0171-0.0347 and 0.0137-0.0289.
3. Centre-point runs M9-M13 share one mixture. The SD of their five means is 0.69, 0.75 and 3.33; the mean printed SD divided by the square root of 3 is 0.50, 0.52 and 2.16. With five runs this cannot separate measured from generated values.
4. Table 6 can be reproduced from the Table 5 means alone (least-squares quadratic fit in the coded factors of Table 3; coefficients agree to the printed rounding, within 0.007). Fitted R2 is 0.9510 (3-day), 0.9800 (28-day), 0.9755 (flow). Table 6 prints 0.95, 0.98, 0.975 under the headings Flow, 3-Day, 28-Day, so the R2 row matches the fits in the order 3-day, 28-day, flow, not the order of its headings.
5. Window scan of the first 3,000 draws: exactly one window per column fits (63, 42, 21). The best other window has a maximum residual of 0.116, 0.115 and 0.670 against 0.005 allowed.
6. Rounder maps: 0 pairs with one or two decimals; 11, 1 and 10 with three.
7. The alternative `SD = mean * (a + b*u)` (constant coefficient of variation plus noise) leaves residuals of 0.258, 0.360 and 1.010.
8. Lin et al. 2019 (*Materials* 12, 458; reference 6, same first author, calcined hwangtoh clay pastes) never uses the words "standard deviation" and contains none of the Table 5 values; it is not an earlier version of this table.
9. Every other numeric column of Tables 3 and 5 was fitted against every 21-draw window of the first 3,000 draws: no window fits except the three SD stretches.

## Not explained

- **Draws 0-20** of the stream (the stretch just before the flow SDs) match no column of Table 3 or Table 5 (check 9), and no table screened in `screen/` has a hit besides the three SD columns. Draws from 84 on were not found in any column either.
- **The Mean columns and the CO2 column of Table 5** do not match this or any other generator in the screen (`screen/t5.csv.*.json` lists only the three SD hits). Their relationship to the SDs is unexplained.
- **Why the SDs would equal these draws** is not established. The paper gives no software for statistics; innocent explanations include a placeholder column, undisclosed error-bar values created for plotting, or an undisclosed computation we have not identified.
- **Table 6's R2 row** is ordered differently from its headings (observation 4); this is unrelated to the SDs.

## Open checks

- Figures 3a, 4a and 4b show markers with small vertical bars. Whether their lengths equal the Table 5 SDs was not measured.
- The original specimen-level measurements and the flow replicate count are not in the paper or in any cited reference we examined (only reference 6 was opened).
- The Data Availability Statement points to "the respective references"; we did not check the others (for example reference 27, the CO2 factors).

## Technical notes

- Generator: `numpy_legacy:uniform`, i.e. `np.random.RandomState(5489).random_sample()`; each double uses two 32-bit Mersenne-Twister words (53-bit mantissa). MATLAB's `rand` after `rng('default')` is bit-identical. Octave needs the state loaded from `mt19937_seed5489_state.txt` (624 words from `RandomState(5489).get_state()[1]`, then `1`).
- Stream positions count doubles from 0. No 32-bit words were consumed before draw 0.
- `diff` in `compare.csv` is published minus generated, where published is the printed two-decimal value, so it is bounded by the rounding step (0.005).
- Table 5 was transcribed from the article XML (cell text kept as printed, e.g. `1.00`); the screen read this match from the article PDF (page 7) and the XML screen did not flag it.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access full-text PDF screen, 2026-11-18).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC10573860.1/PMC10573860.1.pdf [page 7], column 'p7 col@x185 y178' | `np.random.seed(5489)`, then `0.692 + 0.343 * np.random.random_sample(84)` | `rng('default')`, then `0.692 + 0.343 * rand(84, 1)` | 63–83 | 21 of 21 |
| F1B2 | https://pmc-oa-opendata.s3.amazonaws.com/PMC10573860.1/PMC10573860.1.pdf [page 7], column 'p7 col@x323 y178' | `np.random.seed(5489)`, then `0.754 + 0.378 * np.random.random_sample(63)` | `rng('default')`, then `0.754 + 0.378 * rand(63, 1)` | 42–62 | 21 of 21 |
| F1B3 | https://pmc-oa-opendata.s3.amazonaws.com/PMC10573860.1/PMC10573860.1.pdf [page 7], column 'p7 col@x454 y178' | `np.random.seed(5489)`, then `3.335 + 1.668 * np.random.random_sample(42)` | `rng('default')`, then `3.335 + 1.668 * rand(42, 1)` | 21–41 | 21 of 21 |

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
| `README.md` | this write-up |
| `Materials-2023-PMC10573860-10.3390--ma16196385-quaternary-binder-strength-sd.csv` | Table 5 transcribed from the article XML, paper's column names, cell text as printed |
| `table3_design.csv` | Table 3 (coded and mass-% design), used by `checks.py` |
| `replay.py` | regenerates the 63 SD cells with NumPy and writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe for MATLAB / GNU Octave |
| `compare.csv` | published, generated (exact) and diff for each SD cell |
| `checks.py` | the supporting observations above |
| `screen/` | saved `rngdetect screen` output (CPU, ordered/sorted/trend matchers) for Table 5 and every other table, with the CSVs screened in `screen/inputs/` |
| `requirements.txt` | `numpy` |
| `sources/` | downloaded Lin et al. 2019 (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research was supported by the Yunnan Fundamental Research Projects (grant No. 202201BE070001-010 and 202301AU070182) and by the National Research Foundation of Korea (NRF) grant funded by the Korean government (MSIT) (No. RS-2023-00208720 and No. 2022R1F1A1073440). This work was also supported by the Nuclear Safety Research Program through the Korea Foundation Of Nuclear Safety (KoFONS) using the financial resources granted by the Nuclear Safety and Security Commission (NSSC) of the Republic of Korea (No. 1075001384)."
