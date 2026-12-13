# Model Validation Report

| version                                   |   roc_auc |   pr_auc |   brier |    ece |   precision_at_top10pct |   default_capture_at_top10pct |    mae | task                   |   test_rows |
|:------------------------------------------|----------:|---------:|--------:|-------:|------------------------:|------------------------------:|-------:|:-----------------------|------------:|
| M0 Logistic Regression                    |    0.6917 |   0.3322 |  0.2205 | 0.2757 |                  0.3917 |                        0.2141 | 0.4377 | synthetic_uci_1m       |        2400 |
| M1 Calibrated Logistic Regression         |    0.6917 |   0.3322 |  0.1388 | 0.0215 |                  0.3917 |                        0.2141 | 0.2815 | synthetic_uci_1m       |        2400 |
| M2 RandomForest                           |    0.6869 |   0.3323 |  0.139  | 0.023  |                  0.3917 |                        0.2141 | 0.2798 | synthetic_uci_1m       |        2400 |
| M3 Static Roll-Rate Markov Baseline       |    0.9825 |   0.9404 |  0.0054 | 0.0012 |                  0.5158 |                        0.969  | 0.0098 | portfolio_severe_dq_3m |       40000 |
| M4 Segment-Conditioned Roll-Rate Baseline |    0.9843 |   0.9526 |  0.0054 | 0.0012 |                  0.5162 |                        0.9699 | 0.0097 | portfolio_severe_dq_3m |       40000 |
| V5 Residual Bias Correction               |    0.9843 |   0.9526 |  0.0054 | 0.0012 |                  0.5162 |                        0.9699 | 0.0097 | portfolio_severe_dq_3m |       40000 |

Compare models within a task only. M0 through M2 use the synthetic UCI-style sample. M3, M4 and V5 share the same three-month portfolio holdout. The release calibration check applies to V5.
