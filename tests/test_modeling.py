import numpy as np
import pytest
from quant_portfolio.modeling import fit_model
from quant_portfolio.features import make_features


def test_single_class_rejected(bars):
    with pytest.raises(ValueError):
        fit_model(make_features(bars), np.zeros(len(bars)), range(10, 50))
