# Model Comparison and Operating Evaluation

This report compares model baselines, review routing, and retraining policies under offline evaluation. M3, M4 and V5 share a three-month synthetic portfolio holdout. M0 through M2 predict a separate one-month label and are excluded. Positive deltas indicate gains after accounting for metric direction.

## Model Ablation: Baseline vs Card-Risk Specialty Method

| section        | metric                 | baseline            |   baseline_value | method                           |   method_value |   absolute_change |   relative_change_pct | direction   |
|:---------------|:-----------------------|:--------------------|-----------------:|:---------------------------------|---------------:|------------------:|----------------------:|:------------|
| model_ablation | ROC-AUC                | M3 Static Roll-Rate |           0.9825 | M4 Segment-Conditioned Roll-Rate |         0.9843 |            0.0018 |                0.1842 | improvement |
| model_ablation | PR-AUC                 | M3 Static Roll-Rate |           0.9404 | M4 Segment-Conditioned Roll-Rate |         0.9526 |            0.0122 |                1.2963 | improvement |
| model_ablation | Brier                  | M3 Static Roll-Rate |           0.0054 | M4 Segment-Conditioned Roll-Rate |         0.0054 |            0      |                0.3403 | improvement |
| model_ablation | Default Capture@Top10% | M3 Static Roll-Rate |           0.969  | M4 Segment-Conditioned Roll-Rate |         0.9699 |            0.0009 |                0.0969 | improvement |
| model_ablation | MAE                    | M3 Static Roll-Rate |           0.0098 | M4 Segment-Conditioned Roll-Rate |         0.0097 |            0.0001 |                0.8022 | improvement |
| model_ablation | ECE                    | M3 Static Roll-Rate |           0.0012 | M4 Segment-Conditioned Roll-Rate |         0.0012 |           -0.0001 |               -5.9214 | regression  |


## Review Routing: Baseline Threshold vs ARBC

| section              | metric              | baseline              |   baseline_value | method       |   method_value |   absolute_change |   relative_change_pct | direction   |
|:---------------------|:--------------------|:----------------------|-----------------:|:-------------|---------------:|------------------:|----------------------:|:------------|
| review_routing_10pct | Review Precision    | Baseline PD Threshold |           0.538  | ARBC Routing |         0.538  |                 0 |                     0 | unchanged   |
| review_routing_10pct | Risk-Review F1      | Baseline PD Threshold |           0.6915 | ARBC Routing |         0.6915 |                 0 |                     0 | unchanged   |
| review_routing_10pct | Over-Review Rate    | Baseline PD Threshold |           0.462  | ARBC Routing |         0.462  |                -0 |                    -0 | unchanged   |
| review_routing_10pct | Risk Capture Recall | Baseline PD Threshold |           0.9676 | ARBC Routing |         0.9676 |                 0 |                     0 | unchanged   |


## Residual Bias Correction

| section             | metric                 | baseline                         |   baseline_value | method                      |   method_value |   absolute_change |   relative_change_pct | direction   |
|:--------------------|:-----------------------|:---------------------------------|-----------------:|:----------------------------|---------------:|------------------:|----------------------:|:------------|
| residual_correction | ROC-AUC                | M4 Segment-Conditioned Roll-Rate |           0.9843 | V5 Residual Bias Correction |         0.9843 |                 0 |                     0 | unchanged   |
| residual_correction | PR-AUC                 | M4 Segment-Conditioned Roll-Rate |           0.9526 | V5 Residual Bias Correction |         0.9526 |                 0 |                     0 | unchanged   |
| residual_correction | Brier                  | M4 Segment-Conditioned Roll-Rate |           0.0054 | V5 Residual Bias Correction |         0.0054 |                -0 |                    -0 | unchanged   |
| residual_correction | Default Capture@Top10% | M4 Segment-Conditioned Roll-Rate |           0.9699 | V5 Residual Bias Correction |         0.9699 |                 0 |                     0 | unchanged   |
| residual_correction | MAE                    | M4 Segment-Conditioned Roll-Rate |           0.0097 | V5 Residual Bias Correction |         0.0097 |                -0 |                    -0 | unchanged   |
| residual_correction | ECE                    | M4 Segment-Conditioned Roll-Rate |           0.0012 | V5 Residual Bias Correction |         0.0012 |                -0 |                    -0 | unchanged   |


## Operational Backtest Summary

| policy            |   months_tested |   avg_event_rate |   avg_roc_auc |   avg_pr_auc |   avg_brier |   retrain_events |   max_feature_psi |
|:------------------|----------------:|-----------------:|--------------:|-------------:|------------:|-----------------:|------------------:|
| drift_triggered   |               6 |           0.0905 |        0.9454 |       0.895  |      0.0358 |                6 |           13.7449 |
| quarterly_retrain |               6 |           0.0905 |        0.9452 |       0.8949 |      0.0366 |                2 |           13.664  |
| static_model      |               6 |           0.0905 |        0.9454 |       0.8949 |      0.0385 |                1 |           13.664  |


## Interpretation and Limitations

The operational task predicts next-month DQ30+ status. These comparisons describe synthetic data and do not select a deployment policy.


## Claim Boundary

Use synthetic/offline/public-benchmark-aligned wording. Do not imply production JPMC data, real cardholder data, proprietary bureau microdata, or deployed banking decisioning.