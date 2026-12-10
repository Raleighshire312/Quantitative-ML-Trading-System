import pytest
from quant_portfolio.backtest import execute
from quant_portfolio.contracts import Intent, RiskDecision


def test_denied_or_mismatched_decision_never_executes():
    intent = Intent(0, 1, 0.8)
    with pytest.raises(ValueError):
        execute(
            RiskDecision(False, "denied", intent),
            intent,
            index=1,
            reference=10.0,
            cash=100.0,
            holding=0,
            fee=0.0,
            slippage=0.0,
        )
    with pytest.raises(ValueError):
        execute(
            RiskDecision(True, "approved", Intent(0, 0, 0.8)),
            intent,
            index=1,
            reference=10.0,
            cash=100.0,
            holding=0,
            fee=0.0,
            slippage=0.0,
        )
