# Live forecasts

On-time live forecasts with known actuals: 61 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1451 |     3.89 |
| official+bc         |    1451 |     3.07 |
| lgbm                |    1451 |     2.65 |
| chronos             |    1451 |     2.46 |
| ensemble            |    1451 |     2.35 |
| lgbm_morning        |    1403 |     2.17 |
| chronos_morning     |    1403 |     2.23 |
| ensemble_morning    |    1403 |     2.03 |
| chronos_ft          |    1451 |     2.18 |
| ensemble_ft         |    1451 |     2.24 |
| ensemble_ft_morning |    1403 |     1.97 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            377.82 |                     80.84 |                    88.7  |         4157.38 |            2.28 |    1451 |
| official + conformal (benchmark)     |            517.64 |                     69.75 |                    80.08 |         4416.06 |            3.04 |    1451 |
