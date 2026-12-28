# Live forecasts

On-time live forecasts with known actuals: 78 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1853 |     3.77 |
| official+bc         |    1853 |     3.31 |
| lgbm                |    1853 |     2.71 |
| chronos             |    1853 |     3.02 |
| ensemble            |    1853 |     2.65 |
| lgbm_morning        |    1805 |     2.33 |
| chronos_morning     |    1805 |     2.74 |
| ensemble_morning    |    1805 |     2.35 |
| chronos_ft          |    1853 |     2.29 |
| ensemble_ft         |    1853 |     2.34 |
| ensemble_ft_morning |    1805 |     2.09 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            431.44 |                     78.41 |                    87.59 |         4332.15 |            2.63 |    1853 |
| official + conformal (benchmark)     |            556.23 |                     68.48 |                    78.79 |         4653.5  |            3.33 |    1853 |
