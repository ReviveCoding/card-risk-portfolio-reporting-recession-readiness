# Backtesting Validation Report

| month   |   accounts |   observed_default_rate |   avg_score |   brier |    ece |   pr_auc |   precision_at_top10pct |   default_capture_at_top10pct |
|:--------|-----------:|------------------------:|------------:|--------:|-------:|---------:|------------------------:|------------------------------:|
| 2025-07 |      10000 |                  0.0506 |      0.0503 |  0.0045 | 0.0004 |   0.9598 |                   0.493 |                        0.9743 |
| 2025-08 |      10000 |                  0.0525 |      0.0512 |  0.0054 | 0.0014 |   0.9516 |                   0.508 |                        0.9676 |
| 2025-09 |      10000 |                  0.0542 |      0.0527 |  0.0061 | 0.0021 |   0.9491 |                   0.526 |                        0.9705 |
| 2025-10 |      10000 |                  0.0556 |      0.0542 |  0.0056 | 0.0014 |   0.9504 |                   0.538 |                        0.9676 |

Backtesting covers test months with all three subsequent monthly states observed. It emphasizes calibration and top-capacity capture rather than accuracy alone.
