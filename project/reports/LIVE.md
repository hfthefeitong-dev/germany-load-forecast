# Live forecasts

On-time live forecasts with known actuals: 79 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1877 |     3.85 |
| official+bc         |    1877 |     3.38 |
| lgbm                |    1877 |     2.76 |
| chronos             |    1877 |     3.01 |
| ensemble            |    1877 |     2.66 |
| lgbm_morning        |    1825 |     2.35 |
| chronos_morning     |    1825 |     2.73 |
| ensemble_morning    |    1825 |     2.35 |
| chronos_ft          |    1877 |     2.29 |
| ensemble_ft         |    1877 |     2.36 |
| ensemble_ft_morning |    1825 |     2.1  |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            432.16 |                     78.69 |                    87.75 |         4380.21 |            2.64 |    1877 |
| official + conformal (benchmark)     |            576.77 |                     67.66 |                    77.89 |         4672.65 |            3.44 |    1877 |
