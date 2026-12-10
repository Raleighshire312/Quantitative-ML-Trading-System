import pandas as pd
import pytest
from quant_portfolio.backtest import simulate
def test_later_fill_and_accounting():
    bars=pd.DataFrame({"open":[10.,10.,12.],"close":[10.,11.,12.]})
    r=simulate(bars,[0,1],[.9,.1],initial_cash=100,fee=0,slippage=0)
    assert [f["time_index"] for f in r["fills"]]==[1,2]
    assert r["equity"]==pytest.approx([101,102])
    assert r["terminal_holding"]==0

