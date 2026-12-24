# Live forecasts

On-time live forecasts with known actuals: 75 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1787 |     3.73 |
| official+bc         |    1787 |     3.25 |
| lgbm                |    1787 |     2.64 |
| chronos             |    1787 |     2.59 |
| ensemble            |    1787 |     2.42 |
| lgbm_morning        |    1739 |     2.23 |
| chronos_morning     |    1739 |     2.37 |
| ensemble_morning    |    1739 |     2.13 |
| chronos_ft          |    1787 |     2.17 |
| ensemble_ft         |    1787 |     2.24 |
| ensemble_ft_morning |    1739 |     2    |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            396.27 |                     79.63 |                    88.47 |         4240.91 |            2.38 |    1787 |
| official + conformal (benchmark)     |            539.67 |                     68.89 |                    79.46 |         4603.95 |            3.2  |    1787 |
