# Analysis

The analysis notebook (`analysis.ipynb`, added with the first dataset) reads `data/responses.csv` and regenerates every number and figure in `REPORT.md`:

- Planted-error detection, partial-catch and miss rates, overall and by error type and harm grade, with 95% Wilson score intervals.
- Decision-change rates for correct-assistant vs planted-error cases.
- Confidence calibration summaries (mean confidence by outcome category).
- Inter-scorer agreement (Cohen's kappa) from the `scorer1` / `scorer2` columns.
- Retest deltas for the longitudinal arm (assisted-phase unaided impressions vs unaided retest accuracy).

No hand-computed numbers appear in the report. If a figure cannot be regenerated from the published data by this notebook, it does not go in the report.
