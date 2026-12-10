import numpy as np
from quant_portfolio.synthetic import make_bars
from quant_portfolio.features import make_features
from quant_portfolio.splits import chronological
from quant_portfolio.modeling import fit_model


def test_scaler_fits_training_only():
    bars = make_bars(sessions=100)
    features = make_features(bars)
    split = chronological(len(bars))
    labels = np.arange(len(bars)) % 2
    model = fit_model(features, labels, split.train)
    expected = (
        features.iloc[list(split.train)][["ret_1", "vol_10", "volume_change"]]
        .to_numpy(float)
        .mean(axis=0)
    )
    np.testing.assert_allclose(model.named_steps["standardscaler"].mean_, expected)
    changed = features.copy()
    changed.loc[list(split.calibration) + list(split.evaluation), "ret_1"] = 1000.0
    other = fit_model(changed, labels, split.train)
    np.testing.assert_allclose(
        model.named_steps["standardscaler"].mean_,
        other.named_steps["standardscaler"].mean_,
    )
