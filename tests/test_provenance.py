from quant_portfolio.provenance import digest, canonical


def test_canonical():
    assert canonical({"b": 2, "a": 1}) == canonical({"a": 1, "b": 2})
    assert digest(b"a") != digest(b"b")
