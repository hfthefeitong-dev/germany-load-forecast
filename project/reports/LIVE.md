# Live forecasts

On-time live forecasts with known actuals: 80 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1901 |     3.88 |
| official+bc         |    1901 |     3.41 |
| lgbm                |    1901 |     2.78 |
| chronos             |    1901 |     3.04 |
| ensemble            |    1901 |     2.69 |
| lgbm_morning        |    1825 |     2.34 |
| chronos_morning     |    1825 |     2.74 |
| ensemble_morning    |    1825 |     2.34 |
| chronos_ft          |    1901 |     2.31 |
| ensemble_ft         |    1901 |     2.38 |
| ensemble_ft_morning |    1825 |     2.09 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            434.05 |                     78.85 |                    87.9  |         4415.35 |            2.66 |    1901 |
| official + conformal (benchmark)     |            587.04 |                     67.02 |                    77.22 |         4691.57 |            3.51 |    1901 |
