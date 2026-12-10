import numpy as np
from sklearn.metrics import brier_score_loss, log_loss, confusion_matrix

def probability_report(labels, raw, calibrated, base_rate):
    y = np.asarray(labels, int)
    a, b = np.asarray(raw, float), np.asarray(calibrated, float)
    if len(y) == 0 or any(len(v) != len(y) or not np.isfinite(v).all() or ((v < 0) | (v > 1)).any() for v in (a,b)):
        raise ValueError("Invalid probability observations")
    if not np.isfinite(base_rate) or not 0 <= base_rate <= 1: raise ValueError("Invalid baseline")
    bins = []
    for lo, hi in zip(np.linspace(0,1,11)[:-1], np.linspace(0,1,11)[1:]):
        mask = (b >= lo) & ((b < hi) if hi < 1 else (b <= hi))
        if mask.any(): bins.append({"predicted": float(b[mask].mean()), "observed": float(y[mask].mean()), "count": int(mask.sum())})
    return {"observations": len(y), "raw_brier": float(brier_score_loss(y,a)),
            "calibrated_brier": float(brier_score_loss(y,b)),
            "baseline_brier": float(brier_score_loss(y,np.full(len(y),base_rate))),
            "raw_log_loss": float(log_loss(y,a,labels=[0,1])),
            "calibrated_log_loss": float(log_loss(y,b,labels=[0,1])),
            "confusion_matrix": confusion_matrix(y,b > .5,labels=[0,1]).tolist(),
            "reliability": bins}

