from quant_portfolio.pipeline import run


def test_repeatable(tmp_path):
    a = run(42, tmp_path / "a")
    b = run(42, tmp_path / "b")
    assert a == b
    assert (tmp_path / "a" / "metrics.json").read_bytes() == (
        tmp_path / "b" / "metrics.json"
    ).read_bytes()
