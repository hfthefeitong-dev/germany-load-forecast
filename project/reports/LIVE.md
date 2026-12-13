# Live forecasts

On-time live forecasts with known actuals: 68 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1619 |     3.82 |
| official+bc         |    1619 |     3.13 |
| lgbm                |    1619 |     2.6  |
| chronos             |    1619 |     2.44 |
| ensemble            |    1619 |     2.32 |
| lgbm_morning        |    1571 |     2.19 |
| chronos_morning     |    1571 |     2.24 |
| ensemble_morning    |    1571 |     2.04 |
| chronos_ft          |    1619 |     2.13 |
| ensemble_ft         |    1619 |     2.2  |
| ensemble_ft_morning |    1571 |     1.97 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            373.87 |                     81.78 |                    89.56 |         4191.57 |            2.25 |    1619 |
| official + conformal (benchmark)     |            516.67 |                     70.41 |                    80.61 |         4502.52 |            3.05 |    1619 |
