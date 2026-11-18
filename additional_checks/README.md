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

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
