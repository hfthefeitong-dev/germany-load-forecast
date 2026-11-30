# Live forecasts

On-time live forecasts with known actuals: 55 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1307 |     3.64 |
| official+bc         |    1307 |     3.07 |
| lgbm                |    1307 |     2.64 |
| chronos             |    1307 |     2.52 |
| ensemble            |    1307 |     2.36 |
| lgbm_morning        |    1259 |     2.11 |
| chronos_morning     |    1259 |     2.27 |
| ensemble_morning    |    1259 |     2.02 |
| chronos_ft          |    1307 |     2.2  |
| ensemble_ft         |    1307 |     2.24 |
| ensemble_ft_morning |    1259 |     1.95 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            381.3  |                     80.18 |                    87.68 |         4148.09 |            2.3  |    1307 |
| official + conformal (benchmark)     |            502.48 |                     71.16 |                    81.03 |         4344.34 |            2.99 |    1307 |
