# Live forecasts

On-time live forecasts with known actuals: 74 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1777 |     3.72 |
| official+bc         |    1777 |     3.23 |
| lgbm                |    1777 |     2.61 |
| chronos             |    1777 |     2.52 |
| ensemble            |    1777 |     2.37 |
| lgbm_morning        |    1729 |     2.2  |
| chronos_morning     |    1729 |     2.33 |
| ensemble_morning    |    1729 |     2.09 |
| chronos_ft          |    1777 |     2.15 |
| ensemble_ft         |    1777 |     2.22 |
| ensemble_ft_morning |    1729 |     1.98 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            387.47 |                     79.91 |                    88.69 |         4237.66 |            2.33 |    1777 |
| official + conformal (benchmark)     |            534.39 |                     69.05 |                    79.63 |         4598.92 |            3.17 |    1777 |
