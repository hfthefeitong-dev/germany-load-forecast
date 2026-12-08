# Live forecasts

On-time live forecasts with known actuals: 63 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1499 |     3.93 |
| official+bc         |    1499 |     3.02 |
| lgbm                |    1499 |     2.65 |
| chronos             |    1499 |     2.44 |
| ensemble            |    1499 |     2.34 |
| lgbm_morning        |    1451 |     2.22 |
| chronos_morning     |    1451 |     2.21 |
| ensemble_morning    |    1451 |     2.04 |
| chronos_ft          |    1499 |     2.18 |
| ensemble_ft         |    1499 |     2.24 |
| ensemble_ft_morning |    1451 |     2    |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            375.2  |                     81.25 |                    89.06 |         4162.3  |            2.26 |    1499 |
| official + conformal (benchmark)     |            515.31 |                     69.91 |                    80.25 |         4441.55 |            3.02 |    1499 |
