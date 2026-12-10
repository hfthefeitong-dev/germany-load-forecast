# Live forecasts

On-time live forecasts with known actuals: 65 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1547 |     3.91 |
| official+bc         |    1547 |     3.02 |
| lgbm                |    1547 |     2.63 |
| chronos             |    1547 |     2.44 |
| ensemble            |    1547 |     2.33 |
| lgbm_morning        |    1499 |     2.21 |
| chronos_morning     |    1499 |     2.24 |
| ensemble_morning    |    1499 |     2.05 |
| chronos_ft          |    1547 |     2.15 |
| ensemble_ft         |    1547 |     2.22 |
| ensemble_ft_morning |    1499 |     2    |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            375.03 |                     81.45 |                    89.2  |         4166.71 |            2.25 |    1547 |
| official + conformal (benchmark)     |            514.06 |                     70.27 |                    80.61 |         4466.95 |            3    |    1547 |
