# Live forecasts

On-time live forecasts with known actuals: 77 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1849 |     3.77 |
| official+bc         |    1849 |     3.32 |
| lgbm                |    1849 |     2.71 |
| chronos             |    1849 |     3.02 |
| ensemble            |    1849 |     2.65 |
| lgbm_morning        |    1801 |     2.32 |
| chronos_morning     |    1801 |     2.75 |
| ensemble_morning    |    1801 |     2.35 |
| chronos_ft          |    1849 |     2.28 |
| ensemble_ft         |    1849 |     2.33 |
| ensemble_ft_morning |    1801 |     2.09 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            431.25 |                     78.42 |                    87.56 |         4328.38 |            2.63 |    1849 |
| official + conformal (benchmark)     |            556.64 |                     68.42 |                    78.75 |         4651.07 |            3.33 |    1849 |
