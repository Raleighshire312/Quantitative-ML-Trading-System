"""Positionally aligned probability diagnostics."""

import numpy as np
from sklearn.metrics import brier_score_loss, log_loss, confusion_matrix


def _reliability(y, probabilities):
    bins = []
    for left, right in zip(np.linspace(0, 1, 11)[:-1], np.linspace(0, 1, 11)[1:]):
        mask = (probabilities >= left) & (
            probabilities < right if right < 1 else probabilities <= right
        )
        bins.append(
            {
                "left": float(left),
                "right": float(right),
                "count": int(mask.sum()),
                "predicted": float(probabilities[mask].mean()) if mask.any() else None,
                "observed": float(y[mask].mean()) if mask.any() else None,
            }
        )
    return bins


def probability_report(labels, raw, calibrated, base_rate):
    y = np.asarray(labels, int)
    a, b = np.asarray(raw, float), np.asarray(calibrated, float)
    if len(y) == 0 or not np.isin(y, (0, 1)).all():
        raise ValueError("Invalid labels")
    for values in (a, b):
        if (
            len(values) != len(y)
            or not np.isfinite(values).all()
            or ((values < 0) | (values > 1)).any()
        ):
            raise ValueError("Invalid probability observations")
    if not np.isfinite(base_rate) or not 0 <= base_rate <= 1:
        raise ValueError("Invalid baseline")
    return {
        "observations": len(y),
        "raw_brier": float(brier_score_loss(y, a)),
        "calibrated_brier": float(brier_score_loss(y, b)),
        "baseline_brier": float(brier_score_loss(y, np.full(len(y), base_rate))),
        "raw_log_loss": float(log_loss(y, a, labels=[0, 1])),
        "calibrated_log_loss": float(log_loss(y, b, labels=[0, 1])),
        "confusion_matrix": confusion_matrix(y, b > 0.5, labels=[0, 1]).tolist(),
        "raw_reliability": _reliability(y, a),
        "calibrated_reliability": _reliability(y, b),
    }
