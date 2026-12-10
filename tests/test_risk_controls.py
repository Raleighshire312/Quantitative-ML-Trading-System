from quant_portfolio.contracts import Intent
from quant_portfolio.risk_controls import decide


def test_approval_and_denials():
    assert decide(Intent(1, 1, 0.7), price=10, cash=20, holding=0, fresh=True).approved
    assert not decide(
        Intent(1, 1, 0.7), price=10, cash=1, holding=0, fresh=True
    ).approved
    assert not decide(
        Intent(1, 1, float("nan")), price=10, cash=20, holding=0, fresh=True
    ).approved
    assert not decide(
        Intent(1, 1, 0.7), price=10, cash=20, holding=0, fresh=False
    ).approved
