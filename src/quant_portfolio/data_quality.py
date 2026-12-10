"""Read-only, fail-closed inspection of synthetic OHLCV."""
from dataclasses import dataclass
import numpy as np
import pandas as pd

REQUIRED = ("time", "open", "high", "low", "close", "volume")

@dataclass(frozen=True)
class Audit:
    passed: bool
    errors: tuple[str, ...]
    warnings: tuple[str, ...]

def audit_bars(frame: pd.DataFrame, calendar: pd.DatetimeIndex) -> Audit:
    errors = []
    if not isinstance(frame, pd.DataFrame):
        return Audit(False, ("Input must be a DataFrame",), ())
    missing = sorted(set(REQUIRED) - set(frame.columns))
    if missing:
        return Audit(False, (f"Missing columns: {missing}",), ())
    if frame.columns.duplicated().any():
        errors.append("Duplicate columns")
    time = pd.to_datetime(frame["time"], errors="coerce")
    if time.isna().any() or time.dt.tz is None:
        errors.append("Invalid or timezone-naive timestamps")
    else:
        if time.duplicated().any(): errors.append("Duplicate timestamps")
        if not time.is_monotonic_increasing: errors.append("Unordered timestamps")
        if tuple(time) != tuple(calendar): errors.append("Calendar mismatch or missing sessions")
    values = {}
    for name in REQUIRED[1:]:
        if not pd.api.types.is_numeric_dtype(frame[name]): errors.append(f"Non-numeric dtype {name}")
        series = pd.to_numeric(frame[name], errors="coerce")
        values[name] = series
        if not np.isfinite(series.to_numpy(dtype=float)).all(): errors.append(f"Non-finite {name}")
    if all(np.isfinite(v.to_numpy(dtype=float)).all() for v in values.values()):
        if (values["volume"] < 0).any(): errors.append("Negative volume")
        if (pd.concat([values[k] for k in ("open","high","low","close")], axis=1) <= 0).any().any(): errors.append("Non-positive price")
        if ((values["high"] < values["low"]) | (values["high"] < values["open"]) | (values["high"] < values["close"]) |
            (values["low"] > values["open"]) | (values["low"] > values["close"])).any(): errors.append("Inconsistent OHLC")
    return Audit(not errors, tuple(errors), ())



