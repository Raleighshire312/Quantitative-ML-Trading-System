from quant_portfolio.splits import chronological


def test_disjoint_and_purged():
    s = chronological(100)
    assert max(s.train) + 1 < min(s.calibration)
    assert max(s.calibration) + 1 < min(s.evaluation)
    assert not set(s.train) & set(s.evaluation)
