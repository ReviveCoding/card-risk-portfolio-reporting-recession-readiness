# Methodology Note

## Intended use

Offline portfolio analytics demonstration for card-risk reporting, recession-readiness analysis, and model-validation style documentation.

## Data boundary

Public aggregate datasets are used for market context and benchmark alignment. Synthetic account-level data simulate internal-style card reporting, bureau-tradeline-style proxy integration, cross-LOB segmentation, and recession scenario analysis. No proprietary bank, real customer, or real bureau microdata are used.

## Modeling boundary

M0 through M2 fit logistic regression, calibrated logistic regression and random forest to a generated one-month default sample. M3, M4 and V5 predict any DQ60, DQ90 or charge-off state over the next three months, including persistence. These scores measure future status and do not estimate new defaults alone.

The portfolio split leaves three months after each training and validation window for labels to mature. The last three snapshots have unknown outcomes. Roll-rates, Credit Health Timestep scaling and imputation use training data. Residual training excludes each account from its own group rates. Validation selects shrinkage. The held-out comparison uses the same account-months for all three scores. Queues use the latest mature test month with ties resolved by account ID.

## Limitations

The synthetic portfolio does not represent an actual bank portfolio. Public aggregate data cannot validate account-level behavior. The pipeline generates a UCI-style sample and reads no UCI microdata.
