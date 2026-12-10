# Synthetic demonstration results

These values come from seed 42 and a single untouched chronological evaluation interval of 179 fictional sessions. The calibrated model produced probabilities below the illustrative 0.5 trading boundary throughout this interval, so the strategy stayed in cash. This is a valid research outcome, not an omitted backtest. The separate buy-and-hold comparator did trade.

| Measure | Value |
|---|---:|
| Raw Brier score | 0.244737 |
| Calibrated Brier score | 0.254714 |
| Training base-rate Brier score | 0.249808 |
| Strategy return | 0.000000 |
| Strategy trades | 0 |
| Buy-and-hold return | See metrics.json |

Calibration was worse than the raw model on this holdout. The flat strategy has undefined Sharpe because its daily returns have zero variance. These synthetic numbers do not establish profitability or model quality on market data.
