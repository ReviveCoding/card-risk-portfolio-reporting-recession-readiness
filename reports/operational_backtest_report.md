# Operational Backtest Report

Backtest design: train window = 18 months, test window = 6 months. Predict next-month DQ30+ status, including persistent delinquency and charge-offs. At each month-end, prior one-month targets have matured. Each policy uses observed snapshot features and a separate review budget per month.

## Retraining Policy Summary

| policy            |   months_tested |   avg_event_rate |   avg_roc_auc |   avg_pr_auc |   avg_brier |   retrain_events |   max_feature_psi |
|:------------------|----------------:|-----------------:|--------------:|-------------:|------------:|-----------------:|------------------:|
| drift_triggered   |               6 |           0.0905 |        0.9454 |       0.895  |      0.0358 |                6 |           13.7449 |
| quarterly_retrain |               6 |           0.0905 |        0.9452 |       0.8949 |      0.0366 |                2 |           13.664  |
| static_model      |               6 |           0.0905 |        0.9454 |       0.8949 |      0.0385 |                1 |           13.664  |


## Review Capacity Policy Summary

| policy            | score_policy   |   capacity_rate |   review_queue_size |   review_precision |   risk_capture_recall |   risk_review_f1 |   false_safe_rate |   over_review_rate |
|:------------------|:---------------|----------------:|--------------------:|-------------------:|----------------------:|-----------------:|------------------:|-------------------:|
| static_model      | score          |            0.05 |                3000 |             0.9963 |                0.5505 |           0.7091 |            0.4495 |             0.0037 |
| static_model      | score          |            0.1  |                6000 |             0.8015 |                0.8856 |           0.8415 |            0.1144 |             0.1985 |
| static_model      | score          |            0.15 |                9000 |             0.5396 |                0.8943 |           0.673  |            0.1057 |             0.4604 |
| static_model      | score          |            0.2  |               12000 |             0.4079 |                0.9015 |           0.5617 |            0.0985 |             0.5921 |
| quarterly_retrain | score          |            0.05 |                3000 |             0.9963 |                0.5505 |           0.7091 |            0.4495 |             0.0037 |
| quarterly_retrain | score          |            0.1  |                6000 |             0.8013 |                0.8855 |           0.8413 |            0.1145 |             0.1987 |
| quarterly_retrain | score          |            0.15 |                9000 |             0.54   |                0.895  |           0.6736 |            0.105  |             0.46   |
| quarterly_retrain | score          |            0.2  |               12000 |             0.4081 |                0.9018 |           0.5619 |            0.0982 |             0.5919 |
| drift_triggered   | score          |            0.05 |                3000 |             0.9963 |                0.5505 |           0.7091 |            0.4495 |             0.0037 |
| drift_triggered   | score          |            0.1  |                6000 |             0.8012 |                0.8853 |           0.8411 |            0.1147 |             0.1988 |
| drift_triggered   | score          |            0.15 |                9000 |             0.5397 |                0.8945 |           0.6732 |            0.1055 |             0.4603 |
| drift_triggered   | score          |            0.2  |               12000 |             0.4078 |                0.9013 |           0.5616 |            0.0987 |             0.5922 |


## Claim Boundary
This is an offline operational simulation using synthetic account-level data and public benchmark-aligned reporting artifacts. It is not a production bank deployment, not real bureau microdata, and not proprietary cardholder data.
