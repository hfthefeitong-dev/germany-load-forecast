# Live forecasts

On-time live forecasts with known actuals: 72 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1717 |     3.78 |
| official+bc         |    1717 |     3.26 |
| lgbm                |    1717 |     2.64 |
| chronos             |    1717 |     2.5  |
| ensemble            |    1717 |     2.37 |
| lgbm_morning        |    1669 |     2.24 |
| chronos_morning     |    1669 |     2.31 |
| ensemble_morning    |    1669 |     2.1  |
| chronos_ft          |    1717 |     2.15 |
| ensemble_ft         |    1717 |     2.23 |
| ensemble_ft_morning |    1669 |     2.01 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            388.86 |                     80.31 |                    89.23 |         4222.86 |            2.33 |    1717 |
| official + conformal (benchmark)     |            537.94 |                     69.19 |                    79.38 |         4556.44 |            3.16 |    1717 |
