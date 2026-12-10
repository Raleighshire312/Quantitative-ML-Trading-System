# Quantitative ML Trading System — engineering showcase

![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![Tests](https://img.shields.io/badge/tests-pytest-informational) ![Data](https://img.shields.io/badge/data-synthetic-lightgrey)

An offline, reproducible demonstration of market data validation, causal features, probability calibration, chronological evaluation, simulated accounting, and fail-closed risk authorization. It is a sanitized showcase of a larger private research project. **It is ongoing research and engineering work, not a proven profitable trading system.**

## What this demonstrates

- **Data quality:** immutable audit findings for malformed OHLCV and calendar gaps.
- **ML evaluation:** training, calibration, and untouched evaluation intervals, with label-boundary purging.
- **Simulation:** completed-bar decisions, later-open fills, explicit fees and slippage, and terminal accounting.
- **Safety:** immutable intent and risk decision objects; denied decisions cannot reach a fill.
- **Reproducibility:** seeded synthetic data, input and code hashes, dependency versions, deterministic metrics, and automated tests.

## Architecture

```mermaid
flowchart LR
  S[Synthetic OHLCV] --> A[Read-only audit]
  A --> F[Causal features]
  F --> M[Train model]
  M --> C[Calibrate]
  C --> E[Untouched evaluation]
  E --> R[Risk decision]
  R --> B[Offline simulator]
  B --> P[Metrics and charts]
```

## ML evaluation workflow

```mermaid
flowchart LR
  T[Training 60%] --> G[One-bar purge]
  G --> C[Calibration 20%]
  C --> H[One-bar purge]
  H --> E[Evaluation 20%]
  E --> D[Brier, log loss, reliability]
```

## Quickstart

Use Python 3.11 or newer. In a clean virtual environment:

```bash
python -m pip install -e ".[test]"
quant-demo run --seed 42 --output outputs/demo
python -m quant_portfolio run --seed 42 --output outputs/second-demo
python examples/data_quality_failures.py
python -m pytest
python scripts/review_release.py --dry-run
```

The command exits if the output directory exists. Outputs are local and ignored by Git.

## Demonstration results

The checked-in [metrics](assets/demo/metrics.json) and [manifest](assets/demo/manifest.json) come from seed 42 using the single chronological holdout. They represent **fictional data only**; no real-market performance claim follows from them. The [results note](docs/demonstration_results.md) summarizes their exact values.

![Synthetic reliability](assets/demo/reliability.png)
![Synthetic model comparison](assets/demo/model_comparison.png)
![Synthetic equity and drawdown](assets/demo/equity_drawdown.png)

## Repository map

`src/quant_portfolio/` contains the standalone package. `examples/` shows the evaluation and audit failures. `tests/` checks causal behavior, accounting, invalid inputs, and reproduction. `docs/` explains methodology, architecture, risk, provenance, and maintenance.

The demo uses one model family, artificial bars, simple costs, and no broker. Its simulator does not represent market microstructure, corporate actions, or live trading. Future work could add independently sourced public datasets, alternative models, and uncertainty analysis under a declared protocol.

AI tools assisted implementation and documentation. The project owner directed the system design, research framing, safety boundaries, and review; commit history and tests document the public work. See [development provenance](docs/development_provenance.md).

