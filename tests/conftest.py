import pytest
from quant_portfolio.synthetic import make_bars


@pytest.fixture
def bars():
    return make_bars(sessions=100)
