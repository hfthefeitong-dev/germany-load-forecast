# Live forecasts

On-time live forecasts with known actuals: 60 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1427 |     3.83 |
| official+bc         |    1427 |     3.08 |
| lgbm                |    1427 |     2.65 |
| chronos             |    1427 |     2.45 |
| ensemble            |    1427 |     2.34 |
| lgbm_morning        |    1379 |     2.13 |
| chronos_morning     |    1379 |     2.23 |
| ensemble_morning    |    1379 |     2.01 |
| chronos_ft          |    1427 |     2.17 |
| ensemble_ft         |    1427 |     2.24 |
| ensemble_ft_morning |    1379 |     1.95 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            379.52 |                     80.45 |                    88.3  |         4151.24 |            2.28 |    1427 |
| official + conformal (benchmark)     |            516.77 |                     70.01 |                    80.17 |         4403.47 |            3.03 |    1427 |
