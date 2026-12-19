# Live forecasts

On-time live forecasts with known actuals: 72 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1729 |     3.76 |
| official+bc         |    1729 |     3.23 |
| lgbm                |    1729 |     2.61 |
| chronos             |    1729 |     2.48 |
| ensemble            |    1729 |     2.35 |
| lgbm_morning        |    1681 |     2.22 |
| chronos_morning     |    1681 |     2.29 |
| ensemble_morning    |    1681 |     2.08 |
| chronos_ft          |    1729 |     2.12 |
| ensemble_ft         |    1729 |     2.2  |
| ensemble_ft_morning |    1681 |     1.98 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            382.97 |                     80.45 |                     89.3 |         4227.12 |            2.31 |    1729 |
| official + conformal (benchmark)     |            531.51 |                     69.46 |                     79.7 |         4566.27 |            3.13 |    1729 |
