# Live forecasts

On-time live forecasts with known actuals: 54 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1283 |     3.63 |
| official+bc         |    1283 |     3.07 |
| lgbm                |    1283 |     2.62 |
| chronos             |    1283 |     2.53 |
| ensemble            |    1283 |     2.37 |
| lgbm_morning        |    1235 |     2.12 |
| chronos_morning     |    1235 |     2.28 |
| ensemble_morning    |    1235 |     2.03 |
| chronos_ft          |    1283 |     2.21 |
| ensemble_ft         |    1283 |     2.25 |
| ensemble_ft_morning |    1235 |     1.96 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            383.41 |                     79.81 |                    87.45 |         4140.12 |            2.32 |    1283 |
| official + conformal (benchmark)     |            502.83 |                     71.08 |                    80.75 |         4334.88 |            2.98 |    1283 |
