# Quantitative ML Trading System

![Python](https://img.shields.io/badge/Python-3.14-blue) ![CI](https://img.shields.io/badge/CI-GitHub%20Actions-informational) ![Data](https://img.shields.io/badge/data-synthetic-lightgrey)

An offline engineering showcase of data validation, chronological ML evaluation, probability calibration, deterministic risk decisions, and simulated accounting. It is an independently written, sanitized companion to a larger private research project. **It is ongoing research, not evidence of a profitable trading system.**

## What to run

```bash
python -m pip install -e ".[test]"
quant-demo run --seed 42 --output outputs/holdout
quant-demo scenarios --output outputs/scenarios
python -m pytest
python scripts/review_release.py --dry-run
```

Both commands work as `python -m quant_portfolio ...`. They require no broker, credentials, or external market data. Output directories must be new.

| Demonstration | What it proves | Observed result |
|---|---|---|
| Fixed synthetic ML holdout | Data audit, causal features, fit/calibration separation, untouched evaluation | 179 observations; raw Brier 0.244737, calibrated 0.254714; policy return 0, buy-and-hold return -0.003378 |
| Scripted engineering scenarios | Approved and denied decisions, later fills, cost and cash reconciliation | Five decision cases; approved entry and four denials; separate entry/exit fixture ends at 101.938 from 100 |

The calibration result worsened, and the fixed policy made no trades. Those outcomes are retained rather than tuned away. The scenario probabilities are scripted to exercise execution controls and are **not model predictions**. See [results and failure analysis](docs/demonstration_results.md).

## Architecture

```mermaid
flowchart LR
  C[Independent synthetic calendar] --> A[Data audit]
  D[Fictional OHLCV] --> A
  A --> F[Causal features]
  F --> T[Training model]
  T --> K[Separate calibration]
  K --> E[Untouched holdout]
  E --> R[Risk decision]
  R --> X[Offline execution]
  X --> M[Metrics and evidence]
```

```mermaid
flowchart LR
  O[Completed bar intent] --> R{Risk approved?}
  R -->|yes| F[Later observed open fill]
  R -->|no| N[Recorded denial; no fill]
  F --> L[Cash and position ledger]
```

The [methodology](docs/methodology.md) explains the split, label purge, and accounting. [Architecture](docs/architecture.md), [data validation](docs/data_validation.md), [risk controls](docs/risk_and_safety.md), and [reproducibility](docs/reproducibility.md) document the runnable implementation. `src/quant_portfolio/` is the package; `examples/` and `tests/` make its behavior inspectable.

![Raw and calibrated reliability on synthetic data](assets/demo/reliability.png)
![Synthetic Brier comparison](assets/demo/model_comparison.png)
![Synthetic equity and drawdown](assets/demo/equity_drawdown.png)

The synthetic business-day calendar omits exchange holidays. The model uses one algorithm family, simplified costs, and one-unit positions. The simulator cannot establish market profitability, trading readiness, or live execution quality. A future study would need approved public data, declared splits, realistic costs, and independent statistical evidence.

AI tools assisted code and documentation. The owner set the project goal and disclosure boundary; this repository records the public implementation and tests. See [development provenance](docs/development_provenance.md) for the limits of authorship claims.
