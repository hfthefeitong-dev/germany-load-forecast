# Live forecasts

On-time live forecasts with known actuals: 77 days. The pre-registered evaluation
(live/PREREGISTRATION.md) happens after at least 60 days.

## Point forecasts

| model               |   hours |   MAPE % |
|:--------------------|--------:|---------:|
| official            |    1837 |     3.78 |
| official+bc         |    1837 |     3.32 |
| lgbm                |    1837 |     2.71 |
| chronos             |    1837 |     2.95 |
| ensemble            |    1837 |     2.62 |
| lgbm_morning        |    1789 |     2.32 |
| chronos_morning     |    1789 |     2.63 |
| ensemble_morning    |    1789 |     2.29 |
| chronos_ft          |    1837 |     2.24 |
| ensemble_ft         |    1837 |     2.31 |
| ensemble_ft_morning |    1789 |     2.07 |

## Probabilistic forecasts

| method                               |   mean pinball MW |   coverage 80 % (P10-P90) |   coverage 90 % (P5-P95) |   width 80 % MW |   median MAPE % |   hours |
|:-------------------------------------|------------------:|--------------------------:|-------------------------:|----------------:|----------------:|--------:|
| avg(LightGBM + conformal, Chronos-2) |            427.77 |                     78.66 |                    87.59 |         4309.14 |            2.59 |    1837 |
| official + conformal (benchmark)     |            558.01 |                     68.21 |                    78.61 |         4639.91 |            3.33 |    1837 |
