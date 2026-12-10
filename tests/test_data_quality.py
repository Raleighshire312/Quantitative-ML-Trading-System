import numpy as np
from quant_portfolio.data_quality import audit_bars
from quant_portfolio.synthetic import expected_calendar


def test_valid_and_unchanged(bars):
    before = bars.copy(deep=True)
    assert audit_bars(bars, expected_calendar(len(bars))).passed
    assert bars.equals(before)


def test_invalid_cases(bars):
    bad = bars.copy()
    bad.loc[0, "close"] = np.nan
    assert not audit_bars(bad, expected_calendar(len(bars))).passed
    assert not audit_bars(bars.iloc[:-1], expected_calendar(len(bars))).passed
    bad = bars.copy()
    bad.loc[1, "time"] = bad.loc[0, "time"]
    assert not audit_bars(bad, expected_calendar(len(bars))).passed
    bad = bars.copy()
    bad["time"] = bad.time.dt.tz_localize(None)
    assert not audit_bars(bad, expected_calendar(len(bars))).passed
    bad = bars.copy()
    bad.loc[0, "high"] = 0
    assert not audit_bars(bad, expected_calendar(len(bars))).passed
