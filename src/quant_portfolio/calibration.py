import numpy as np
from sklearn.linear_model import LogisticRegression


def fit_sigmoid(raw, labels):
    raw = np.asarray(raw, float)
    labels = np.asarray(labels, int)
    if (
        not np.isfinite(raw).all()
        or ((raw < 0) | (raw > 1)).any()
        or len(set(labels)) != 2
    ):
        raise ValueError("Calibration requires finite probabilities and two classes")
    model = LogisticRegression(random_state=0)
    model.fit(raw.reshape(-1, 1), labels)
    return model


def calibrated(model, raw):
    return model.predict_proba(np.asarray(raw, float).reshape(-1, 1))[:, 1]
