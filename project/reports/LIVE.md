# Live forecasts

On-time live forecasts with known actuals: 72 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1729 |     3.77 |
| official+bc         |    1729 |     3.24 |
| lgbm                |    1729 |     2.62 |
| chronos             |    1729 |     2.49 |
| ensemble            |    1729 |     2.36 |
| lgbm_morning        |    1681 |     2.22 |
| chronos_morning     |    1681 |     2.31 |
| ensemble_morning    |    1681 |     2.09 |
| chronos_ft          |    1729 |     2.14 |
| ensemble_ft         |    1729 |     2.22 |
| ensemble_ft_morning |    1681 |     1.99 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            385.89 |                     80.16 |                    89.07 |         4227.12 |            2.32 |    1729 |
| official + conformal (benchmark)     |            534.41 |                     69.17 |                    79.47 |         4566.27 |            3.14 |    1729 |
