# Card Risk Portfolio Dashboard Artifact

This dashboard artifact supports credit-card risk reporting, portfolio monitoring, recession-readiness analysis, review-capacity decisioning, and data-validation communication.

## Dashboard Outputs

- Interactive HTML: `reports/dashboard/card_risk_portfolio_dashboard.html`
- Markdown summary: `reports/card_risk_dashboard_artifact.md`

## Executive KPI Summary

| Metric                   | Value          |
|:-------------------------|:---------------|
| PR-AUC                   | 0.940 -> 0.953 |
| ROC-AUC                  | 0.983 -> 0.984 |
| Top-10% Default Capture  | 0.969 -> 0.970 |
| 10% Review F1            | 0.692          |
| 10% Review Precision     | 0.538          |
| Risk-Capture Recall      | 0.968          |
| Quarterly Avg PR-AUC     | 0.895          |
| Quarterly Avg ROC-AUC    | 0.945          |
| Quarterly Retrain Events | 2              |

## Views Included

1. The first three metrics compare M3 static and M4 segment roll-rates on the same three-month severe-DQ holdout.
2. Review-capacity tradeoffs: precision, F1, and risk-capture recall where available.
3. Operational backtest: static versus quarterly versus drift-triggered retraining.
4. Validation and reporting artifact inventory.

## Claim Boundary

This is a synthetic/offline and public-data-aligned reporting artifact. It does not use proprietary bank data, real cardholder data, proprietary bureau microdata, JPMC internal systems, or deployed banking decisioning.

## Evaluation Interpretation

The separate operational simulation compares static, quarterly and drift-triggered retraining on next-month DQ30+ status.
