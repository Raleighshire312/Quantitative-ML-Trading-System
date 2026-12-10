import pytest
from quant_portfolio.evaluation import probability_report


def test_brier_and_invalid_probability():
    r = probability_report([0, 1], [0, 1], [0, 1], 0.5)
    assert r["raw_brier"] == 0
    assert r["baseline_brier"] == pytest.approx(0.25)
    with pytest.raises(ValueError):
        probability_report([0], [2], [0.5], 0.5)
