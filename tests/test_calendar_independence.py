from quant_portfolio.data_quality import audit_bars
from quant_portfolio.synthetic import expected_calendar, make_bars


def test_expected_calendar_is_independent_of_observed_rows():
    calendar = expected_calendar(100)
    bars = make_bars(sessions=100)
    assert audit_bars(bars, calendar).passed
    assert not audit_bars(bars.drop(index=20), calendar).passed
