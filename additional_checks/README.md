# Additional checks

`second_reproduction/` is a second, independent reproduction of the Table 5 standard deviations,
made when the PMC PDF screen found the same 63 cells on page 7 of the article PDF. It reaches the
same result (63 of 63 cells from MATLAB's default stream, draws 21-41, 42-62 and 63-83) and adds:

- a window scan of the first 3,000 draws: exactly one window per column fits;
- rounder affine maps: none with one or two decimals;
- the alternative `SD = mean * (a + b*u)` (constant coefficient of variation plus noise), which does not fit;
- reference 6 (Lin et al. 2019, *Materials* 12, 458) contains none of the Table 5 values;
- every numeric column of Tables 3 and 5 against every 21-draw window, and an `rngdetect screen` of all 12 tables (`screen/`): only the three SD columns match.

Run `python replay.py` and `python checks.py` inside `second_reproduction/`.
