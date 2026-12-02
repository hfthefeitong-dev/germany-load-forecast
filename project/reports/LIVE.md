# Live forecasts

On-time live forecasts with known actuals: 57 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1355 |     3.77 |
| official+bc         |    1355 |     3.12 |
| lgbm                |    1355 |     2.68 |
| chronos             |    1355 |     2.49 |
| ensemble            |    1355 |     2.37 |
| lgbm_morning        |    1307 |     2.14 |
| chronos_morning     |    1307 |     2.27 |
| ensemble_morning    |    1307 |     2.04 |
| chronos_ft          |    1355 |     2.21 |
| ensemble_ft         |    1355 |     2.26 |
| ensemble_ft_morning |    1307 |     1.97 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            381.75 |                     80.15 |                    87.97 |         4148.72 |            2.3  |    1355 |
| official + conformal (benchmark)     |            519.22 |                     69.3  |                    79.7  |         4364.42 |            3.06 |    1355 |
