# Live forecasts

On-time live forecasts with known actuals: 69 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1643 |     3.83 |
| official+bc         |    1643 |     3.22 |
| lgbm                |    1643 |     2.61 |
| chronos             |    1643 |     2.44 |
| ensemble            |    1643 |     2.32 |
| lgbm_morning        |    1595 |     2.21 |
| chronos_morning     |    1595 |     2.25 |
| ensemble_morning    |    1595 |     2.06 |
| chronos_ft          |    1643 |     2.13 |
| ensemble_ft         |    1643 |     2.2  |
| ensemble_ft_morning |    1595 |     1.98 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            374.52 |                     81.56 |                    89.59 |         4199.79 |            2.26 |    1643 |
| official + conformal (benchmark)     |            529.11 |                     69.63 |                    79.67 |         4514.27 |            3.12 |    1643 |
