# Live forecasts

On-time live forecasts with known actuals: 70 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1667 |     3.8  |
| official+bc         |    1667 |     3.23 |
| lgbm                |    1667 |     2.63 |
| chronos             |    1667 |     2.44 |
| ensemble            |    1667 |     2.33 |
| lgbm_morning        |    1619 |     2.22 |
| chronos_morning     |    1619 |     2.25 |
| ensemble_morning    |    1619 |     2.07 |
| chronos_ft          |    1667 |     2.12 |
| ensemble_ft         |    1667 |     2.21 |
| ensemble_ft_morning |    1619 |     1.99 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            375.88 |                     81.34 |                    89.62 |         4208.43 |            2.27 |    1667 |
| official + conformal (benchmark)     |            529.86 |                     69.53 |                    79.6  |         4525.78 |            3.13 |    1667 |
