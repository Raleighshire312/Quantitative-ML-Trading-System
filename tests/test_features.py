from quant_portfolio.features import make_features


def test_future_change_preserves_prefix(bars):
    first = make_features(bars)
    changed = bars.copy()
    changed.loc[99, "close"] *= 10
    second = make_features(changed)
    assert first.iloc[:99].equals(second.iloc[:99])
