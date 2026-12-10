import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from .features import COLUMNS


def fit_model(features, labels, indices):
    x = features.iloc[list(indices)][list(COLUMNS)].to_numpy(float)
    y = np.asarray(labels)[list(indices)]
    if not np.isfinite(x).all() or len(set(y)) != 2:
        raise ValueError("Training data must be finite and contain two classes")
    model = make_pipeline(
        StandardScaler(), LogisticRegression(max_iter=1000, random_state=0)
    )
    model.fit(x, y)
    return model


def probabilities(model, features, indices):
    x = features.iloc[list(indices)][list(COLUMNS)].to_numpy(float)
    if not np.isfinite(x).all():
        raise ValueError("Non-finite features")
    return model.predict_proba(x)[:, 1]
