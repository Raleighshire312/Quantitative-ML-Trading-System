"""Expanding chronological evaluation with disjoint synthetic test windows."""

from quant_portfolio.synthetic import make_bars
from quant_portfolio.features import make_features
from quant_portfolio.modeling import fit_model, probabilities
from quant_portfolio.calibration import fit_sigmoid, calibrated

bars = make_bars()
features = make_features(bars)
labels = (bars.close.shift(-1) > bars.close).astype(int).to_numpy()
for start, end in ((600, 700), (700, 800), (800, 899)):
    train = tuple(range(10, start - 101))
    calibration = tuple(range(start - 100, start - 1))
    evaluation = tuple(range(start, end))
    model = fit_model(features, labels, train)
    calibrator = fit_sigmoid(
        probabilities(model, features, calibration), labels[list(calibration)]
    )
    scores = calibrated(calibrator, probabilities(model, features, evaluation))
    print(f"Synthetic fold {start}:{end}: {len(scores)} untouched observations")
