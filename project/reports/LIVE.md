# Live forecasts

On-time live forecasts with known actuals: 76 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1811 |     3.8  |
| official+bc         |    1811 |     3.32 |
| lgbm                |    1811 |     2.7  |
| chronos             |    1811 |     2.84 |
| ensemble            |    1811 |     2.58 |
| lgbm_morning        |    1763 |     2.32 |
| chronos_morning     |    1763 |     2.5  |
| ensemble_morning    |    1763 |     2.24 |
| chronos_ft          |    1811 |     2.23 |
| ensemble_ft         |    1811 |     2.3  |
| ensemble_ft_morning |    1763 |     2.07 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            423.8  |                     78.69 |                    87.41 |         4264.27 |            2.55 |    1811 |
| official + conformal (benchmark)     |            558.43 |                     68.08 |                    78.52 |         4621.92 |            3.32 |    1811 |
