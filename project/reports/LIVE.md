# Live forecasts

On-time live forecasts with known actuals: 73 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1739 |     3.75 |
| official+bc         |    1739 |     3.24 |
| lgbm                |    1739 |     2.61 |
| chronos             |    1739 |     2.47 |
| ensemble            |    1739 |     2.34 |
| lgbm_morning        |    1691 |     2.21 |
| chronos_morning     |    1691 |     2.29 |
| ensemble_morning    |    1691 |     2.08 |
| chronos_ft          |    1739 |     2.12 |
| ensemble_ft         |    1739 |     2.2  |
| ensemble_ft_morning |    1691 |     1.98 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            382.13 |                     80.56 |                    89.36 |         4228.52 |            2.3  |    1739 |
| official + conformal (benchmark)     |            531.9  |                     69.41 |                    79.7  |         4570.53 |            3.14 |    1739 |
