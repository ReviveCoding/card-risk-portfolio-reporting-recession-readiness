# Card Risk Portfolio Reporting & Recession Readiness Analytics Framework

A SQL-first, public-data-augmented, offline card-risk analytics framework for delinquency migration, roll-rate reporting, data validation, calibrated risk scoring, residual bias correction, recession scenario analysis, and executive/regulator-style reporting.

On 40,000 synthetic account-months from July through October 2025, average precision rose from 0.9404 for M3 to 0.9526 for M4. At a fixed October budget of 1,000 reviews among 10,000 accounts, the baseline and ARBC each captured 538 of 556 positives and reached an F1 of 0.6915. [Holdout results](TECHNICAL_REPORT.md)

## What this project demonstrates

This project simulates the end-to-end workflow of a card-risk reporting and recession-readiness analytics team:

1. Build a synthetic account-level card portfolio mart with realistic risk mechanisms.
2. Use public aggregate credit-card benchmarks for market context and plausibility checks.
3. Run SQL-first card-risk reporting for monthly KPIs, delinquency buckets, roll rates, vintage/cohort, segment risk, bureau-style overlays, and Tableau-ready extracts.
4. Validate reporting data quality with exception logs, control checks, and a PASS/REVIEW/BLOCK release gate.
5. Compare vanilla risk baselines against specialty-enhanced modules:
   - Credit Health Timestep, inspired by health-state alignment.
   - Structured risk path plus residual bias correction.
   - Asymmetric risk-boundary review routing.
6. Produce executive, methodology, validation, public benchmark, recession-readiness, monitoring, model-card, and mock regulator-response reports.
7. Decompose risk drivers, monitor drift with PSI, summarize monthly backtesting behavior, reconcile SQL outputs against Python recomputation, and evaluate review-capacity/scenario-sensitivity robustness.

## Claim boundaries

This project uses public aggregate credit-card risk benchmarks and synthetic account-level card portfolio data. Public aggregate datasets are used for market context and benchmark-alignment analysis. Synthetic account-level data are used only to simulate internal-style reporting, bureau-tradeline-style proxy integration, cross-LOB segmentation, and recession-readiness workflow. No proprietary bank data, real customer-level cardholder data, real bureau microdata, or production bank deployment is used or claimed.

## Data sources used as public references

The repository includes sample/fallback public-reference files so it runs offline. Optional ingestion scripts can be extended to replace these files with current public downloads.

| Source | Role in this project | Boundary |
|---|---|---|
| FRED DRCCLACBS | Credit-card delinquency aggregate benchmark | Aggregate market context only |
| FRED CORCCACBS | Credit-card charge-off aggregate benchmark | Aggregate market context only |
| Philadelphia Fed Large Bank Credit Card and Mortgage Data | Large-bank aggregate card benchmark | Aggregate FR Y-14M-derived public data, not microdata |
| UCI Default of Credit Card Clients | Reference schema for a generated one-month sample | The pipeline uses synthetic records |
| Synthetic card mart | Account-level reporting simulation | Not real bank or bureau data |

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
make run
make test
```

The pipeline does not require internet access. It generates sample public-reference files, synthetic account-level card data, SQL outputs, model metrics, figures, and Markdown reports.

## Main commands

```bash
make run      # run the full pipeline with default sample size
make run-small # run a smaller validation sample, 500 accounts x 12 months
make test     # run pytest
make audit    # verify required artifacts and repository hygiene
make clean    # remove generated outputs, figures, reports, processed data, and database
```

## Output highlights

- `outputs/portfolio_kpi_monthly.csv`
- `outputs/roll_rate_matrix.csv`
- `outputs/model_ablation_summary.csv`
- `outputs/review_queue_comparison.csv`
- `outputs/recession_scenario_summary.csv`
- `outputs/risk_driver_decomposition.csv`
- `outputs/drift_monitoring_summary.csv`
- `outputs/backtest_validation_summary.csv`
- `outputs/tableau_dashboard_extract.csv`
- `outputs/review_capacity_sensitivity.csv`
- `outputs/scenario_sensitivity_grid.csv`
- `outputs/sql_python_reconciliation.csv`
- `outputs/source_inventory.csv`
- `outputs/artifact_manifest.csv`
- `reports/executive_risk_summary.md`
- `reports/mock_regulator_response.md`
- `reports/release_decision.md`
- `reports/control_matrix.md`
- `reports/risk_driver_decomposition_report.md`
- `reports/monitoring_drift_report.md`
- `reports/backtesting_validation_report.md`
- `reports/model_card.md`
- `reports/monitoring_plan.md`
- `reports/data_dictionary.md`
- `reports/tableau_dashboard_spec.md`
- `reports/performance_evaluation_console_summary.txt`
- `reports/review_capacity_sensitivity_report.md`
- `reports/scenario_sensitivity_report.md`
- `reports/reconciliation_governance_report.md`
- `reports/responsible_use_and_fair_lending_boundary.md`
- `figures/dashboard_portfolio_overview.png`
- `figures/dashboard_roll_rate.png`
- `figures/dashboard_recession_scenario.png`
- `figures/risk_driver_contribution.png`
- `figures/drift_monitoring_psi.png`
- `figures/review_capacity_sensitivity.png`
- `figures/scenario_sensitivity_grid.png`

## Reproducing the checked-in portfolio backtest

```bash
python -m src.run_pipeline --accounts 10000 --months 25
python -m src.run_operational_backtest --train-months 18 --test-months 6
python -m src.generate_model_comparison_summary
python -m src.build_dashboard_artifacts
```

The three-month portfolio task predicts DQ60, DQ90 or charge-off in any of the next three months, including persistent states. The last three snapshots have no mature label. Train and validation windows each have three months for outcomes to mature before the next window. At least 12 months are required.

- Training fits the roll-rates, scaling and imputation. Residual training excludes each account from its own group rates. Validation selects the correction weight.
- The July to October 2025 holdout contains 40,000 account-months. M3 and M4 average precision was 0.9404 and 0.9526. Validation selected zero residual weight, so V5 matched M4.
- In October, both the baseline and ARBC reviewed 1,000 of 10,000 accounts and achieved F1 of 0.6915. Ties are resolved by account ID. The inflated pool is an intermediate candidate set.
- The UCI-style one-month sample and next-month operational DQ30+ backtest have different targets. Their scores are reported separately.

## Local and GitHub runnable checks

- `scripts/run_quickstart.sh` runs the full pipeline and test suite.
- `.github/workflows/ci.yml` provides a GitHub Actions workflow using Python 3.11.
- `docs/LOCAL_RUNBOOK.md` documents local execution and expected outputs.
- `reports/performance_evaluation_console_summary.txt` records the 500-account x 12-month smoke run.
- `.gitignore` excludes Python cache files and local database artifacts.

## Additional validation controls

The latest reinforcement adds:

- SQL/Python reconciliation of latest-month KPI outputs.
- Source inventory and explicit public/synthetic claim-boundary artifact.
- Review-capacity sensitivity across 5%, 10%, 15%, 20%, and 30% operating points.
- Scenario-sensitivity grid and monotonicity checks for recession-readiness assumptions.
- Responsible-use and fair-lending boundary note.
- Artifact manifest in CSV/JSON form.
- Project audit command and GitHub CI audit step.

These checks document reconciliation, review-capacity sensitivity, scenario robustness, and reproducibility beyond the baseline model evaluation.

## Technical report

[PDF, 6 pages](TECHNICAL_REPORT.pdf) · [LaTeX source](TECHNICAL_REPORT.tex) · [Short report](TECHNICAL_REPORT.md)
