# Scenario Sensitivity and Assumption Robustness Report

This report evaluates whether recession-readiness outputs behave consistently over a grid of macro, utilization, payment, and bureau-stress assumptions. It is a robustness check for scenario design, not a regulatory stress test.

## Monotonicity checks

| dimension                        | monotonic_loss_pass   |   points_checked |
|:---------------------------------|:----------------------|-----------------:|
| unemployment_shock_pp            | True                  |                4 |
| utilization_multiplier           | True                  |                3 |
| bureau_stress_multiplier         | True                  |                3 |
| payment_ratio_multiplier_inverse | True                  |                3 |

## Highest expected-loss scenarios

|   unemployment_shock_pp |   utilization_multiplier |   payment_ratio_multiplier |   bureau_stress_multiplier |   avg_predicted_severe_dq_rate |   expected_loss_proxy | tail_watch_flag   |
|------------------------:|-------------------------:|---------------------------:|---------------------------:|-------------------------------:|----------------------:|:------------------|
|                     3.5 |                     1.18 |                        0.8 |                        1.4 |                         0.1423 |           4.44374e+06 | True              |
|                     3.5 |                     1.18 |                        0.8 |                        1.2 |                         0.1398 |           4.32568e+06 | True              |
|                     3.5 |                     1.18 |                        0.9 |                        1.4 |                         0.1387 |           4.29296e+06 | True              |
|                     3.5 |                     1.18 |                        0.8 |                        1   |                         0.1373 |           4.20763e+06 | True              |
|                     3.5 |                     1.18 |                        0.9 |                        1.2 |                         0.1362 |           4.17491e+06 | True              |
|                     3.5 |                     1.08 |                        0.8 |                        1.4 |                         0.1362 |           4.14411e+06 | True              |
|                     3.5 |                     1.18 |                        1   |                        1.4 |                         0.1351 |           4.14218e+06 | True              |
|                     3.5 |                     1.18 |                        0.9 |                        1   |                         0.1337 |           4.05685e+06 | True              |
|                     3.5 |                     1.08 |                        0.8 |                        1.2 |                         0.1337 |           4.02606e+06 | True              |
|                     3.5 |                     1.18 |                        1   |                        1.2 |                         0.1326 |           4.02413e+06 | True              |
|                     3.5 |                     1.08 |                        0.9 |                        1.4 |                         0.1325 |           3.99334e+06 | True              |
|                     3.5 |                     1.08 |                        0.8 |                        1   |                         0.1312 |           3.908e+06   | True              |
