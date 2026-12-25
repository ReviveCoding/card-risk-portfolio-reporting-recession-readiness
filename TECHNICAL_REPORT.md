# Card delinquency forecasts under a fixed review budget

Technical report · card-risk-portfolio-reporting-recession-readiness

A portfolio score and a review queue have different targets. The score estimates whether an account will be in DQ60, DQ90 or charge-off during the next three months. A queue must select a fixed number of accounts. Persistent delinquency counts as a positive, so the target includes more than new defaults.

## Cohort construction

The account mart is synthetic. FRED and Philadelphia Fed series supply aggregate context. They cannot validate individual predictions. The separate one-month sample used for M0 through M2 has a different horizon and does not enter the M3 through V5 comparison.

Training and validation each allow three months for outcomes to mature. The final three snapshots have unknown outcomes. Fit roll rates, health-time scaling and imputation on training records. Exclude an account from its own group rates when training the residual. Validation chooses how much of that residual to retain.

## From scores to reviews

On 40,000 account-months from July through October 2025, average precision rose from 0.9404 for M3 to 0.9526 for M4. Validation gave the residual zero weight. V5 therefore reproduced M4.

| Mature month | Accounts | Positive rate | Precision at 10% | Capture at 10% |
| --- | ---: | ---: | ---: | ---: |
| July | 10,000 | 5.06% | 49.3% | 97.43% |
| October | 10,000 | 5.56% | 53.8% | 96.76% |

The October queue contains 538 positives among 1,000 reviews and leaves 18 of 556 outside. Its F1 is $2(538)/(1000+556)=0.6915$. Both the baseline and ARBC reach that value with ties broken by account ID. Count only the final queue when checking capacity. An expanded candidate pool is an intermediate step.

## Sensitivity

Reconcile each month against the backtest CSV, then compare policies at the same review fraction across the capacity sweep. The October tie gives no evidence of an incremental benefit at 10%. Repeated monthly records can belong to the same account, limiting independent-sample interpretations.

## Source record

- [Project documentation at c4d56bd9a](https://github.com/ReviveCoding/card-risk-portfolio-reporting-recession-readiness/blob/c4d56bd9ac7832a60ecc3e5a5d0542a04eb44e18/README.md)
- [outputs/backtest_validation_summary.csv](https://github.com/ReviveCoding/card-risk-portfolio-reporting-recession-readiness/blob/c4d56bd9ac7832a60ecc3e5a5d0542a04eb44e18/outputs/backtest_validation_summary.csv)
- [reports/methodology_note.md](https://github.com/ReviveCoding/card-risk-portfolio-reporting-recession-readiness/blob/c4d56bd9ac7832a60ecc3e5a5d0542a04eb44e18/reports/methodology_note.md)
- [reports/review_capacity_sensitivity_report.md](https://github.com/ReviveCoding/card-risk-portfolio-reporting-recession-readiness/blob/c4d56bd9ac7832a60ecc3e5a5d0542a04eb44e18/reports/review_capacity_sensitivity_report.md)
