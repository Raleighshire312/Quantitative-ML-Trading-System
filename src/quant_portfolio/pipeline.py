"""Single fixed holdout with separate scripted engineering scenarios."""

from pathlib import Path
import numpy as np
from .synthetic import make_bars, expected_calendar
from .data_quality import audit_bars
from .features import make_features
from .splits import chronological
from .modeling import fit_model, probabilities
from .calibration import fit_sigmoid, calibrated
from .evaluation import probability_report
from .backtest import simulate
from .provenance import digest, canonical, manifest
from .reporting import charts


def run(seed=42, output=Path("outputs/demo")):
    output = Path(output)
    if output.exists():
        raise FileExistsError(f"Output exists: {output}")
    calendar = expected_calendar(900)
    bars = make_bars(seed, sessions=len(calendar))
    audit = audit_bars(bars, calendar)
    if not audit.passed:
        raise ValueError(audit.errors)
    features = make_features(bars)
    labels = (bars["close"].shift(-1) > bars["close"]).astype(int).to_numpy()
    split = chronological(len(bars))
    model = fit_model(features, labels, split.train)
    cal_raw = probabilities(model, features, split.calibration)
    cal = fit_sigmoid(cal_raw, labels[list(split.calibration)])
    raw = probabilities(model, features, split.evaluation)
    pred = calibrated(cal, raw)
    classification = probability_report(
        labels[list(split.evaluation)],
        raw,
        pred,
        float(np.mean(labels[list(split.train)])),
    )
    strategy = simulate(bars, split.evaluation, pred)
    hold = simulate(bars, split.evaluation, np.ones(len(pred)), policy=False)
    cash = {"return": 0.0, "equity": [1000.0] * len(pred)}
    metrics = {
        "schema_version": 2,
        "synthetic": True,
        "protocol": "single chronological holdout 60/20/20; one-bar label purge",
        "classification": classification,
        "simulation": {"strategy": strategy, "buy_and_hold": hold, "cash": cash},
    }
    config = {
        "sessions": len(bars),
        "policy_boundary": 0.5,
        "initial_cash": 1000.0,
        "fee": 0.02,
        "slippage": 0.0001,
    }
    proof = manifest(
        seed,
        config,
        digest(bars.to_csv(index=False).encode()),
        metrics,
        Path(__file__).resolve().parent.parent,
    )
    proof["calendar_sha256"] = digest("\n".join(map(str, calendar)).encode())
    output.mkdir(parents=True)
    (output / "metrics.json").write_bytes(canonical(metrics) + b"\n")
    (output / "manifest.json").write_bytes(canonical(proof) + b"\n")
    charts(metrics, output, initial_cash=config["initial_cash"])
    return metrics
