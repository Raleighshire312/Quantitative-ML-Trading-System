import pytest
from quant_portfolio.calibration import fit_sigmoid


def test_invalid_calibration_rejected():
    with pytest.raises(ValueError):
        fit_sigmoid([0.2, 0.3], [1, 1])
