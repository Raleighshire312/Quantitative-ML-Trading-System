# Demonstration results and failure analysis

The checked-in holdout uses seed 42, 900 fictional daily bars, and one chronological 60/20/20 train/calibration/evaluation protocol with one-bar label purges. Its 179 evaluation observations were not used to fit the scaler, classifier, or calibrator.

| Measure | Verified synthetic value |
|---|---:|
| Raw Brier score | 0.244737 |
| Calibrated Brier score | 0.254714 |
| Training base-rate Brier score | 0.249808 |
| Policy return and trades | 0.000000; 0 |
| Matched buy-and-hold return | -0.003378 |
| Policy Sharpe | Undefined: zero return variance |

The calibrator produced probabilities below the illustrative 0.5 entry boundary throughout the holdout. The policy stayed in cash. Calibration worsened the Brier score relative to raw output. These outcomes are retained as evidence of evaluation discipline. They do not imply that the model generalizes to markets.

The separate scripted scenarios are engineering fixtures. One approved entry and four denials make the authorization path visible. A two-decision account fixture buys one unit at reference 10 and sells at reference 12. With 0.02 commission per fill and 0.1% adverse slippage per fill, final cash is 101.938 from initial cash 100. Commission totals 0.04; adverse slippage totals 0.022; total execution cost is 0.062. These values reconcile independently from fill records.

An earlier version derived the expected calendar from observed timestamps, so missing generated sessions could pass the main audit. It also reported a `costs` number that contained commissions while slippage was embedded in fill prices. Version 0.2 uses an independently declared calendar and names commission, slippage, and total execution cost separately. The old results remain available in Git history.

All data and figures are synthetic. The accounting fixture is a deterministic test, not a performance experiment.
