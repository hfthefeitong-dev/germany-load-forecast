# Live forecasts

On-time live forecasts with known actuals: 64 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1523 |     3.93 |
| official+bc         |    1523 |     3    |
| lgbm                |    1523 |     2.63 |
| chronos             |    1523 |     2.44 |
| ensemble            |    1523 |     2.33 |
| lgbm_morning        |    1475 |     2.2  |
| chronos_morning     |    1475 |     2.22 |
| ensemble_morning    |    1475 |     2.04 |
| chronos_ft          |    1523 |     2.16 |
| ensemble_ft         |    1523 |     2.22 |
| ensemble_ft_morning |    1475 |     1.99 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            374.7  |                     81.35 |                    89.17 |         4163.3  |            2.25 |    1523 |
| official + conformal (benchmark)     |            513.82 |                     70.19 |                    80.43 |         4454.76 |            3.01 |    1523 |
