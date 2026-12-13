from pathlib import Path
import pandas as pd

ROOT = Path(".")
OUT = ROOT / "outputs"
REP = ROOT / "reports"

def pct(x):
    return f"{x*100:.1f}%"

rows = []

# 1. Model ablation evidence
ablation = pd.read_csv(OUT / "model_ablation_summary.csv")

portfolio = ablation.loc[ablation["task"] == "portfolio_severe_dq_3m"]
if portfolio["test_rows"].nunique() != 1:
    raise ValueError("Inconsistent portfolio test populations")
m3 = portfolio[portfolio["version"].str.startswith("M3 ")].iloc[0]
m4 = portfolio[portfolio["version"].str.contains("M4 Segment", case=False)].iloc[0]
v5 = portfolio[portfolio["version"].str.contains("V5 Residual", case=False)].iloc[0]

def add_metric(section, metric, baseline_name, baseline_value, method_name, method_value, higher_is_better=True):
    baseline_value = float(baseline_value)
    method_value = float(method_value)
    abs_delta = method_value - baseline_value
    if not higher_is_better:
        abs_delta = -abs_delta
    rel_delta = abs_delta / baseline_value if baseline_value else float('nan')
    direction = "unchanged" if abs(abs_delta) < 1e-12 else ("improvement" if abs_delta > 0 else "regression")
    rows.append({
        "section": section,
        "metric": metric,
        "baseline": baseline_name,
        "baseline_value": baseline_value,
        "method": method_name,
        "method_value": method_value,
        "absolute_change": abs_delta,
        "relative_change_pct": rel_delta * 100,
        "direction": direction
    })

for metric, column, higher in [
    ("ROC-AUC", "roc_auc", True), ("PR-AUC", "pr_auc", True),
    ("Brier", "brier", False), ("Default Capture@Top10%", "default_capture_at_top10pct", True),
    ("MAE", "mae", False), ("ECE", "ece", False),
]:
    add_metric("model_ablation", metric, "M3 Static Roll-Rate", m3[column],
               "M4 Segment-Conditioned Roll-Rate", m4[column], higher)
    add_metric("residual_correction", metric, "M4 Segment-Conditioned Roll-Rate", m4[column],
               "V5 Residual Bias Correction", v5[column], higher)

# 2. Review routing evidence at 10% capacity
review = pd.read_csv(OUT / "review_capacity_sensitivity.csv")
base = review[(review["strategy"] == "baseline_pd_threshold") & (review["capacity_rate"].round(2) == 0.10)].iloc[0]
arbc = review[(review["strategy"] == "asymmetric_risk_boundary_correction") & (review["capacity_rate"].round(2) == 0.10)].iloc[0]

add_metric("review_routing_10pct", "Review Precision", "Baseline PD Threshold", base["review_precision"], "ARBC Routing", arbc["review_precision"], True)
add_metric("review_routing_10pct", "Risk-Review F1", "Baseline PD Threshold", base["risk_review_f1"], "ARBC Routing", arbc["risk_review_f1"], True)
add_metric("review_routing_10pct", "Over-Review Rate", "Baseline PD Threshold", base["over_review_rate"], "ARBC Routing", arbc["over_review_rate"], False)
add_metric("review_routing_10pct", "Risk Capture Recall", "Baseline PD Threshold", base["risk_capture_recall"], "ARBC Routing", arbc["risk_capture_recall"], True)

# 3. Operational backtest evidence
op = pd.read_csv(OUT / "operational_retraining_summary.csv")

if base["review_queue_size"] != arbc["review_queue_size"] or base["month"] != arbc["month"]:
    raise ValueError("Only equal-capacity queues from the same month are comparable")
summary_df = pd.DataFrame(rows)
summary_df.to_csv(OUT / "model_comparison_metrics.csv", index=False)

report = []
report.append("# Model Comparison and Operating Evaluation\n")
report.append("This report compares model baselines, review routing, and retraining policies under offline evaluation. M3, M4 and V5 share a three-month synthetic portfolio holdout. M0 through M2 predict a separate one-month label and are excluded. Positive deltas indicate gains after accounting for metric direction.\n")

report.append("## Model Ablation: Baseline vs Card-Risk Specialty Method\n")
report.append(summary_df[summary_df["section"]=="model_ablation"].round(4).to_markdown(index=False))

report.append("\n\n## Review Routing: Baseline Threshold vs ARBC\n")
report.append(summary_df[summary_df["section"]=="review_routing_10pct"].round(4).to_markdown(index=False))

report.append("\n\n## Residual Bias Correction\n")
report.append(summary_df[summary_df["section"]=="residual_correction"].round(4).to_markdown(index=False))


report.append("\n\n## Operational Backtest Summary\n")
report.append(op.round(4).to_markdown(index=False))
report.append("\n\n## Interpretation and Limitations\n")
report.append("The operational task predicts next-month DQ30+ status. These comparisons describe synthetic data and do not select a deployment policy.")

report.append("\n\n## Claim Boundary\n")
report.append("Use synthetic/offline/public-benchmark-aligned wording. Do not imply production JPMC data, real cardholder data, proprietary bureau microdata, or deployed banking decisioning.")

(REP / "model_comparison_summary.md").write_text("\n".join(report), encoding="utf-8")

print("Saved outputs/model_comparison_metrics.csv")
print("Saved reports/model_comparison_summary.md")
