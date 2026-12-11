# Live forecasts

On-time live forecasts with known actuals: 66 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1570 |     3.88 |
| official+bc         |    1570 |     3.05 |
| lgbm                |    1570 |     2.63 |
| chronos             |    1570 |     2.44 |
| ensemble            |    1570 |     2.33 |
| lgbm_morning        |    1522 |     2.2  |
| chronos_morning     |    1522 |     2.23 |
| ensemble_morning    |    1522 |     2.04 |
| chronos_ft          |    1570 |     2.14 |
| ensemble_ft         |    1570 |     2.21 |
| ensemble_ft_morning |    1522 |     1.98 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            374.85 |                     81.53 |                    89.24 |         4174.59 |            2.25 |    1570 |
| official + conformal (benchmark)     |            513.4  |                     70.45 |                    80.76 |         4477.7  |            3    |    1570 |
