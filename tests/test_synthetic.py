from quant_portfolio.synthetic import make_bars


def test_seed_repeatable():
    assert make_bars().equals(make_bars())
    assert not make_bars(seed=1).equals(make_bars(seed=2))
