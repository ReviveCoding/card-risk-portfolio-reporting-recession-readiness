# Monitoring and Drift Report

| feature                  | baseline_window    | recent_window      |    psi | status   |
|:-------------------------|:-------------------|:-------------------|-------:|:---------|
| utilization              | 2025-07 to 2025-08 | 2025-12 to 2026-01 | 0.046  | PASS     |
| payment_to_balance_ratio | 2025-07 to 2025-08 | 2025-12 to 2026-01 | 0.0112 | PASS     |
| bureau_stress_score      | 2025-07 to 2025-08 | 2025-12 to 2026-01 | 0.0223 | PASS     |
| credit_health_shift      | 2025-07 to 2025-08 | 2025-12 to 2026-01 | 0.0234 | PASS     |
| residual_corrected_prob  | 2025-07 to 2025-08 | 2025-12 to 2026-01 | 0.001  | PASS     |
| balance                  | 2025-07 to 2025-08 | 2025-12 to 2026-01 | 0.0094 | PASS     |

PSI thresholds: PASS < 0.10, WATCH < 0.25, REVIEW >= 0.25. `credit_health_shift` is monitored instead of raw Credit Health Timestep because raw timestep naturally increases as a portfolio matures. The report is a monitoring-style artifact for local/public-synthetic demonstration, not a bank production monitoring system.
