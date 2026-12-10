# Live evaluation (pre-registered)

The evaluation fixed in [`live/PREREGISTRATION.md`](../live/PREREGISTRATION.md) (committed 2026-09-25, before the first live forecast). The daily interim scores are in [`LIVE.md`](LIVE.md); this file is the evaluation. Produced by `python -m loadfc live_final` ([`live_evaluation.py`](../src/loadfc/live_evaluation.py)); the numbers are also in [`live_evaluation.json`](live_evaluation.json).

## Sample

- **Evaluated:** 2026-12-10 13:03 (Europe/Berlin), with SMARD load downloaded at that time (last actual hour: 2026-12-10 11:00).
- **Period:** 2026-10-02 to **2026-12-09**, the last day whose actual load was complete on the evaluation day.
- **Days:** 64 on-time days, 1537 hours (24 per day, 25 on 2026-10-25 when the clocks went back).
- **Excluded:** 6 days whose manifest says `"on_time": false` (2026-09-26, 2026-10-10, 2026-10-15, 2026-10-26, 2026-11-16, 2026-11-22); on-time forecasts for days after the cutoff (2026-12-10, 2026-12-11). No on-time day up to the cutoff lacked actuals.
- **Integrity:** every stored forecast matches the SHA-256 in its manifest (72 files). The Git commit that added each evaluated forecast is dated before its 12:00 deadline.

## Results

Point forecasts: MAPE; DM test on daily mean absolute percentage error. A negative DM statistic means the challenger has the lower loss. Diebold-Mariano: Newey-West variance with 7 lags, two-sided, α = 0.05.

| Hypothesis | Challenger | Benchmark | Days | Hours | MAPE challenger | MAPE benchmark | Change | Days better | DM stat | p | Result |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| H1 (primary), vs official | Ensemble (LightGBM + zero-shot Chronos-2, load to D-2) | Official TSO forecast | 64 | 1537 | 2.32 % | 3.93 % | -40.9 % | 54 of 64 | -4.62 | < 0.001 | **holds** |
| H1 (primary), vs official + bias correction | Ensemble (LightGBM + zero-shot Chronos-2, load to D-2) | Official forecast + bias correction | 64 | 1537 | 2.32 % | 3.00 % | -22.5 % | 43 of 64 | -3.57 | < 0.001 | **holds** |
| H2: morning load of D-1 | Ensemble + load of D-1 until 08:00 | Ensemble (LightGBM + zero-shot Chronos-2, load to D-2) | 62 | 1489 | 2.03 % | 2.21 % | -8.1 % | 37 of 62 | -2.56 | 0.011 | **holds** |
| H3: fine-tuned Chronos-2 | Ensemble with fine-tuned Chronos-2 | Ensemble (LightGBM + zero-shot Chronos-2, load to D-2) | 64 | 1537 | 2.22 % | 2.32 % | -4.4 % | 37 of 64 | -1.52 | 0.128 | **does not hold** |

Probabilistic forecasts (H4): mean pinball loss over P5, P10, P25, P50, P75, P90, P95; DM test on daily mean pinball loss.

| | Mean pinball | Coverage 80 % (P10–P90) | Coverage 90 % (P5–P95) | Width 80 % |
|---|---:|---:|---:|---:|
| avg(LightGBM + conformal, Chronos-2) | 373 MW | 81.5 % | 89.3 % | 4165 MW |
| Official + conformal (benchmark) | 512 MW | 70.5 % | 80.7 % | 4466 MW |

Pinball loss -27.1 %, lower on 50 of 64 days, DM statistic -4.87, p < 0.001. Both intervals of our forecast cover within ±5 percentage points of nominal: yes. **H4 holds.**

## Conclusions

- **H1 (primary) holds.** The ensemble's MAPE is 2.32 %, against 3.93 % for the official forecast (p < 0.001) and 3.00 % for the official forecast with bias correction (p < 0.001).
- **H2 holds.** Adding the load of D-1 until 08:00 changes the ensemble's MAPE from 2.21 % to 2.03 % on the 62 days on which the morning load was complete at issue time (p 0.011).
- **H3 does not hold.** Fine-tuning Chronos-2 changes the ensemble's MAPE from 2.32 % to 2.22 % (p 0.128); the difference is not significant at 5 %, so the live test does not show that fine-tuning helps.
- **H4 holds.** Pinball loss 373 MW against 512 MW (p < 0.001); coverage 81.5 % (80 %) and 89.3 % (90 %). The benchmark's intervals are too narrow (70.5 % and 80.7 %).

## Choices the pre-registration left open

Fixed in the code before its first run, and applied to all four hypotheses alike, unless marked otherwise:

- **Loss in the DM test for point forecasts:** absolute percentage error, because MAPE is the pre-registered metric. With absolute error in MW, the loss used in the backtest reports, the conclusions are the same: H1a DM -4.40, p < 0.001; H1b DM -3.66, p < 0.001; H2 DM -2.36, p 0.018; H3 DM -1.44, p 0.149.
- **Whole days only:** a day counts only if every hour of actual load and of the official forecast is known, and a comparison uses only days on which both forecasts exist for every hour. This is why H2 has fewer days: on 2 days the morning load was not complete when the forecast was issued, so the morning variants were not produced.
- **Gaps:** excluded days are skipped, and the Newey-West variance treats the remaining daily losses as consecutive.
- **Result rule:** a hypothesis holds if the challenger's loss is lower and the two-sided DM test is significant at 5 %; H1 is tested against both benchmarks, H4 also needs both coverages within ±5 percentage points.
- **Multiple comparisons (sensitivity check, added after seeing the results):** the pre-registration sets α = 0.05 for each of the five tests, without correction. With a Bonferroni level of 0.05 / 5 = 0.01 instead, H2 (p 0.011) would no longer be significant; every other conclusion stays the same.

## Limits

- 64 days from October to December: autumn and early winter only, no Christmas, no spring PV peak. The backtest periods cover the rest of the year.
- The official forecast is the version archived on SMARD; it may have been updated after D-1 10:00, which would give it more information, not less.
- SMARD revises provisional load values; the actuals are those available on the evaluation day.
