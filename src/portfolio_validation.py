"""Observation windows for the synthetic three-month severe-DQ task."""

import numpy as np
import pandas as pd

HORIZON = 3
TARGET = 'default_next_3m'


def forward_outcomes(snapshot: pd.DataFrame) -> pd.Series:
    """Leave an outcome unknown unless all three subsequent months are observed."""
    s = snapshot.sort_values(['account_id', 'month'])
    if s.duplicated(['account_id', 'month']).any():
        raise ValueError('Duplicate account-month')
    month = pd.to_datetime(s['month']).dt.to_period('M')
    severe = s['delinquency_bucket'].isin(['DQ60', 'DQ90', 'CHARGEOFF'])
    severe = severe.astype(float).where(s['delinquency_bucket'].notna())
    group = s['account_id']
    future = pd.concat([
        severe.groupby(group).shift(-i).where(month.groupby(group).shift(-i) == month + i)
        for i in range(1, HORIZON + 1)
    ], axis=1)
    return future.max(axis=1, skipna=False).reindex(snapshot.index)


def temporal_split(month: pd.Series) -> pd.Series:
    """Purge three full months after fitting and after validation, then censor the tail."""
    months = sorted(month.unique())
    usable = len(months) - 3 * HORIZON
    if usable < 3:
        raise ValueError('Need at least 12 months for a purged three-month backtest')
    train_end = min(usable - 2, int(usable * .55))
    valid_start = train_end + HORIZON
    valid_end = HORIZON + max(train_end + 1, int(usable * .75))
    split = pd.Series('purged', index=months)
    split.iloc[:train_end] = 'train'
    split.iloc[valid_start:valid_end] = 'validation'
    split.iloc[valid_end + HORIZON:-HORIZON] = 'test'
    split.iloc[-HORIZON:] = 'unobserved'
    return month.map(split)


def fit_rollrates(data: pd.DataFrame) -> pd.DataFrame:
    """Freeze training rates. Cross-fit residual training inputs by leaving each account out."""
    data = data.copy()
    data['split'] = temporal_split(data['month'])
    train = data.loc[data['split'].eq('train') & data[TARGET].notna()]
    if train['account_id'].nunique() < 2:
        raise ValueError('Need mature outcomes for at least two training accounts')
    y = train[TARGET]
    account = train.groupby('account_id')[TARGET]
    prior = (y.sum() - account.transform('sum')) / (len(y) - account.transform('size'))
    fallback = pd.Series(y.mean(), index=data.index)
    fallback.loc[train.index] = prior
    for keys, name in [
        (['delinquency_bucket'], 'static_rollrate_prob'),
        (['fico_band', 'delinquency_bucket'], 'segment_rollrate_prob'),
    ]:
        group = train.groupby(keys)[TARGET]
        own = train.groupby(keys + ['account_id'])[TARGET]
        other_n = group.transform('size') - own.transform('size')
        other_sum = group.transform('sum') - own.transform('sum')
        rates = data[keys].join(group.mean().rename(name), on=keys)[name]
        rates.loc[train.index] = other_sum / other_n.replace(0, np.nan)
        data[name] = rates.fillna(fallback)
        fallback = data[name]
    return data


def evaluable_rows(data: pd.DataFrame) -> pd.DataFrame:
    test = data.loc[data['split'].eq('test') & data[TARGET].notna()]
    if test.empty:
        raise ValueError('No fully observed test outcomes')
    return test


def latest_evaluable_month(data: pd.DataFrame) -> pd.DataFrame:
    test = evaluable_rows(data)
    return test.loc[test['month'].eq(test['month'].max())].sort_values('account_id').copy()
