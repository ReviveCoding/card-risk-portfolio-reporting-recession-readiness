# Risk Boundary Review Routing Report

| strategy                            | month   |   review_queue_size |   review_rate |   review_precision |   risk_capture_recall |   risk_review_f1 |   exposure_weighted_recall |   false_safe_rate |   over_review_rate |
|:------------------------------------|:--------|--------------------:|--------------:|-------------------:|----------------------:|-----------------:|---------------------------:|------------------:|-------------------:|
| baseline_pd_threshold               | 2025-10 |                1000 |        0.1    |             0.538  |                0.9676 |           0.6915 |                     0.9043 |            0.0324 |             0.462  |
| inflated_risk_boundary              | 2025-10 |                2478 |        0.2478 |             0.2187 |                0.9748 |           0.3573 |                     0.9403 |            0.0252 |             0.7813 |
| asymmetric_risk_boundary_correction | 2025-10 |                1000 |        0.1    |             0.538  |                0.9676 |           0.6915 |                     0.9043 |            0.0324 |             0.462  |

The asymmetric routing layer first inflates the candidate review set using weak but informative risk signals, then deflates/re-ranks the queue using residual-corrected risk scores.
