# Live forecasts

On-time live forecasts with known actuals: 71 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1690 |     3.78 |
| official+bc         |    1690 |     3.25 |
| lgbm                |    1690 |     2.63 |
| chronos             |    1690 |     2.47 |
| ensemble            |    1690 |     2.35 |
| lgbm_morning        |    1642 |     2.22 |
| chronos_morning     |    1642 |     2.28 |
| ensemble_morning    |    1642 |     2.08 |
| chronos_ft          |    1690 |     2.14 |
| ensemble_ft         |    1690 |     2.22 |
| ensemble_ft_morning |    1642 |     1.99 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            379.39 |                     80.53 |                    89.59 |         4216.16 |            2.3  |    1690 |
| official + conformal (benchmark)     |            531.74 |                     69.23 |                    79.53 |         4538.52 |            3.14 |    1690 |
