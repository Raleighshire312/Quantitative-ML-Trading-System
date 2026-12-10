import pandas as pd
import pytest
from quant_portfolio.backtest import simulate


def test_later_fill_and_independent_accounting():
    bars = pd.DataFrame({"open": [10.0, 10.0, 12.0], "close": [10.0, 11.0, 12.0]})
    result = simulate(
        bars, (0, 1), (0.9, 0.1), initial_cash=100.0, fee=0.02, slippage=0.001
    )
    assert [fill["time_index"] for fill in result["fills"]] == [1, 2]
    assert result["terminal_cash"] == pytest.approx(101.938)
    assert result["commission_cost"] == pytest.approx(0.04)
    assert result["slippage_cost"] == pytest.approx(0.022)
    assert result["total_execution_cost"] == pytest.approx(0.062)
    assert result["terminal_holding"] == 0


def test_duplicate_and_out_of_range_indices_fail():
    bars = pd.DataFrame({"open": [10.0, 10.0, 12.0], "close": [10.0, 11.0, 12.0]})
    with pytest.raises(ValueError):
        simulate(bars, (0, 0), (0.9, 0.1))
    with pytest.raises(ValueError):
        simulate(bars, (2,), (0.9,))
