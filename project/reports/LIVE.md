# Live forecasts

On-time live forecasts with known actuals: 56 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1331 |     3.7  |
| official+bc         |    1331 |     3.09 |
| lgbm                |    1331 |     2.66 |
| chronos             |    1331 |     2.5  |
| ensemble            |    1331 |     2.37 |
| lgbm_morning        |    1283 |     2.13 |
| chronos_morning     |    1283 |     2.26 |
| ensemble_morning    |    1283 |     2.03 |
| chronos_ft          |    1331 |     2.2  |
| ensemble_ft         |    1331 |     2.25 |
| ensemble_ft_morning |    1283 |     1.96 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            381.06 |                     80.24 |                    87.9  |         4149.83 |            2.3  |    1331 |
| official + conformal (benchmark)     |            506.44 |                     70.32 |                    80.62 |         4354.49 |            3.01 |    1331 |
