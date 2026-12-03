# Live forecasts

On-time live forecasts with known actuals: 58 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1379 |     3.83 |
| official+bc         |    1379 |     3.13 |
| lgbm                |    1379 |     2.69 |
| chronos             |    1379 |     2.47 |
| ensemble            |    1379 |     2.37 |
| lgbm_morning        |    1331 |     2.15 |
| chronos_morning     |    1331 |     2.25 |
| ensemble_morning    |    1331 |     2.03 |
| chronos_ft          |    1379 |     2.2  |
| ensemble_ft         |    1379 |     2.27 |
| ensemble_ft_morning |    1331 |     1.97 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            380.59 |                     80.28 |                    88.25 |         4147.29 |            2.29 |    1379 |
| official + conformal (benchmark)     |            522.63 |                     69.04 |                    79.55 |         4375.9  |            3.07 |    1379 |
