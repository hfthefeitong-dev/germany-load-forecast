# Live forecasts

On-time live forecasts with known actuals: 67 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1595 |     3.84 |
| official+bc         |    1595 |     3.07 |
| lgbm                |    1595 |     2.61 |
| chronos             |    1595 |     2.44 |
| ensemble            |    1595 |     2.32 |
| lgbm_morning        |    1547 |     2.19 |
| chronos_morning     |    1547 |     2.23 |
| ensemble_morning    |    1547 |     2.03 |
| chronos_ft          |    1595 |     2.13 |
| ensemble_ft         |    1595 |     2.2  |
| ensemble_ft_morning |    1547 |     1.97 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            374.22 |                     81.63 |                    89.4  |         4182.81 |            2.25 |    1595 |
| official + conformal (benchmark)     |            511.31 |                     70.6  |                    81.07 |         4490.38 |            3    |    1595 |
