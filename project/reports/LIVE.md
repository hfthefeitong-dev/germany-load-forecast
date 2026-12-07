# Live forecasts

On-time live forecasts with known actuals: 62 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1475 |     3.92 |
| official+bc         |    1475 |     3.03 |
| lgbm                |    1475 |     2.65 |
| chronos             |    1475 |     2.45 |
| ensemble            |    1475 |     2.35 |
| lgbm_morning        |    1427 |     2.2  |
| chronos_morning     |    1427 |     2.22 |
| ensemble_morning    |    1427 |     2.04 |
| chronos_ft          |    1475 |     2.16 |
| ensemble_ft         |    1475 |     2.23 |
| ensemble_ft_morning |    1427 |     1.98 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            376.12 |                     81.22 |                    88.88 |         4161.03 |            2.27 |    1475 |
| official + conformal (benchmark)     |            515.39 |                     69.83 |                    80.27 |         4427.98 |            3.03 |    1475 |
