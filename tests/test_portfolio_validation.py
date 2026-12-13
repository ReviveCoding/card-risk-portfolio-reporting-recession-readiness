"""Regression tests for label maturity, holdout isolation and fixed-capacity review."""
import numpy as np
import pandas as pd
import pytest

from src.generate_reports import _calibration_passes
from src.portfolio_validation import (
    TARGET, fit_rollrates, forward_outcomes, latest_evaluable_month, temporal_split,
)
from src.run_operational_backtest import _build_target, _feature_columns, _review_metrics
from src.run_risk_boundary_routing import queue_flags
from src.utils import ROOT


def test_outcomes_require_three_calendar_months_per_account():
    data = pd.DataFrame({
        'account_id': [1] * 5 + [2] * 4,
        'month': ['2024-01', '2024-02', '2024-03', '2024-04', '2024-05',
                  '2024-01', '2024-02', '2024-04', '2024-05'],
        'delinquency_bucket': ['CURRENT'] * 4 + ['DQ60'] * 5,
    })
    actual = forward_outcomes(data.sample(frac=1, random_state=4)).sort_index()
    assert actual.iloc[:2].tolist() == [0, 1]
    assert actual.iloc[2:].isna().all()


@pytest.mark.parametrize('length', [12, 15, 25])
def test_boundaries_are_purged(length):
    split = temporal_split(pd.Series(pd.period_range('2024-01', periods=length, freq='M').astype(str)))
    for left, right in [('train', 'validation'), ('validation', 'test')]:
        assert split[split == left].index.max() + 3 < split[split == right].index.min()
    assert split.iloc[-3:].eq('unobserved').all()


def test_group_rates_never_fit_on_holdout_or_own_training_outcomes():
    months = pd.period_range('2024-01', periods=25, freq='M').astype(str)
    df = pd.MultiIndex.from_product([[1, 2, 3], months], names=['account_id', 'month']).to_frame(index=False)
    df['delinquency_bucket'] = 'CURRENT'
    df['fico_band'] = 'prime'
    df[TARGET] = df['account_id'].eq(1).astype(int)
    df.loc[df['month'] == months[-4], 'fico_band'] = 'unseen'
    rows = fit_rollrates(df)
    train = rows['split'].eq('train')
    rates = ['static_rollrate_prob', 'segment_rollrate_prob']
    assert (rows.loc[train & rows['account_id'].eq(1), rates] == 0).all().all()
    np.testing.assert_allclose(rows.loc[~train, rates], 1 / 3)
    df.loc[~train, TARGET] = 1 - df.loc[~train, TARGET]
    pd.testing.assert_frame_equal(rows[rates], fit_rollrates(df)[rates])


def test_zero_event_month_is_retained_and_ties_do_not_increase_review_capacity():
    data = pd.DataFrame({
        'month': ['2025-01'] * 4 + ['2025-02'] * 4,
        'account_id': [3, 1, 4, 2] * 2, 'split': 'test', TARGET: [1] * 4 + [0] * 4,
        'base_prob': .1, 'residual_corrected_prob': .1, 'utilization': .4,
        'payment_to_balance_ratio': .2, 'bureau_stress_score': .3, 'delinquency_bucket': 'CURRENT',
    })
    rows = queue_flags(latest_evaluable_month(data), 2, .05, 2)
    assert rows['month'].eq('2025-02').all()
    for flag in ['baseline_pd_threshold', 'arbc_review_queue']:
        assert rows.loc[rows[flag], 'account_id'].tolist() == [1, 2]


def test_operational_inputs_and_targets_are_point_in_time():
    data = pd.DataFrame({
        'account_id': [1, 1, 1], '_op_month': ['2025-01', '2025-02', '2025-04'],
        'delinquency_bucket': ['CURRENT', 'DQ30', 'DQ60'], 'balance': 10,
        TARGET: 1, 'residual': 1., 'pred_residual': 0., 'base_prob': .1,
        'segment_rollrate_prob': 1., 'residual_corrected_prob': 1., 'future_hint': 1.,
    })
    assert _feature_columns(data) == (['balance'], ['delinquency_bucket'])
    assert _build_target(data)['_op_target'].tolist() == [1]
    metrics = _review_metrics(np.array([1, 0, 1, 0]), np.array([.9, .8, .2, .1]),
                              .50, np.array([1, 1, 2, 2]))
    assert metrics['review_precision'] == 1.


def test_release_checks_routed_model_even_if_another_model_has_zero_error():
    models = pd.DataFrame({'version': ['M3', 'V5 Residual Bias Correction'], 'ece': [0., .3]})
    assert not _calibration_passes(models, .15)
    assert not _calibration_passes(models.iloc[:1], .15)
    models.loc[1, 'ece'] = .1
    assert _calibration_passes(models, .15)


def test_backtest_and_routing_use_same_mature_test_population():
    monthly = pd.read_csv(ROOT / 'outputs/backtest_validation_summary.csv')
    models = pd.read_csv(ROOT / 'outputs/model_ablation_summary.csv')
    portfolio = models[models['task'] == 'portfolio_severe_dq_3m'].set_index('version')
    assert len(portfolio) == 3
    assert portfolio['test_rows'].eq(monthly['accounts'].sum()).all()
    routing = pd.read_csv(ROOT / 'outputs/review_capacity_sensitivity.csv')
    assert routing['month'].eq(monthly['month'].max()).all()
    bounded = routing[routing['strategy'] != 'inflated_risk_boundary']
    n = monthly.iloc[-1]['accounts']
    assert bounded['review_queue_size'].eq((n * bounded['capacity_rate']).astype(int).clip(lower=1)).all()
