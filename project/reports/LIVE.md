# Live forecasts

On-time live forecasts with known actuals: 59 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1403 |     3.82 |
| official+bc         |    1403 |     3.12 |
| lgbm                |    1403 |     2.68 |
| chronos             |    1403 |     2.48 |
| ensemble            |    1403 |     2.37 |
| lgbm_morning        |    1355 |     2.15 |
| chronos_morning     |    1355 |     2.26 |
| ensemble_morning    |    1355 |     2.03 |
| chronos_ft          |    1403 |     2.2  |
| ensemble_ft         |    1403 |     2.27 |
| ensemble_ft_morning |    1355 |     1.97 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            383.1  |                     79.97 |                    87.88 |         4148.01 |            2.3  |    1403 |
| official + conformal (benchmark)     |            521.26 |                     69.49 |                    79.83 |         4390.62 |            3.07 |    1403 |
