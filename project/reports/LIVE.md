# Live forecasts

On-time live forecasts with known actuals: 74 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1766 |     3.73 |
| official+bc         |    1766 |     3.23 |
| lgbm                |    1766 |     2.61 |
| chronos             |    1766 |     2.49 |
| ensemble            |    1766 |     2.35 |
| lgbm_morning        |    1718 |     2.21 |
| chronos_morning     |    1718 |     2.31 |
| ensemble_morning    |    1718 |     2.09 |
| chronos_ft          |    1766 |     2.14 |
| ensemble_ft         |    1766 |     2.21 |
| ensemble_ft_morning |    1718 |     1.98 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            385.69 |                     80.41 |                    89.13 |         4235.15 |            2.31 |    1766 |
| official + conformal (benchmark)     |            534.52 |                     69.2  |                    79.67 |         4590.89 |            3.17 |    1766 |
