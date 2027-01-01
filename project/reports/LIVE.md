# Live forecasts

On-time live forecasts with known actuals: 81 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1925 |     3.97 |
| official+bc         |    1925 |     3.49 |
| lgbm                |    1925 |     2.85 |
| chronos             |    1925 |     3.04 |
| ensemble            |    1925 |     2.72 |
| lgbm_morning        |    1825 |     2.34 |
| chronos_morning     |    1825 |     2.74 |
| ensemble_morning    |    1825 |     2.34 |
| chronos_ft          |    1925 |     2.34 |
| ensemble_ft         |    1925 |     2.43 |
| ensemble_ft_morning |    1825 |     2.09 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            436.09 |                     78.86 |                    87.9  |         4436.23 |            2.68 |    1925 |
| official + conformal (benchmark)     |            608    |                     66.23 |                    76.36 |         4714.06 |            3.63 |    1925 |
