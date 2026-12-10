"""Read-only audit with independent calendar expectations."""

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
    if not isinstance(frame, pd.DataFrame):
        return Audit(False, ("Input must be a DataFrame",), ())
    errors: list[str] = []
    if frame.columns.duplicated().any():
        return Audit(False, ("Duplicate columns",), ())
    missing = sorted(set(REQUIRED) - set(frame.columns))
    if missing:
        return Audit(False, (f"Missing columns: {missing}",), ())
    if frame.empty:
        return Audit(False, ("Empty observations",), ())
    if not isinstance(calendar, pd.DatetimeIndex) or calendar.tz is None:
        return Audit(False, ("Invalid expected calendar",), ())
    try:
        time = pd.to_datetime(frame["time"], errors="coerce")
        if time.isna().any() or time.dt.tz is None:
            errors.append("Invalid or timezone-naive timestamps")
        else:
            if time.duplicated().any():
                errors.append("Duplicate timestamps")
            if not time.is_monotonic_increasing:
                errors.append("Unordered timestamps")
            if tuple(time) != tuple(calendar):
                errors.append("Calendar mismatch or missing sessions")
    except (TypeError, AttributeError, ValueError):
        errors.append("Invalid timestamps")
    values: dict[str, pd.Series] = {}
    for name in REQUIRED[1:]:
        if not pd.api.types.is_numeric_dtype(frame[name]):
            errors.append(f"Non-numeric dtype {name}")
        try:
            values[name] = pd.to_numeric(frame[name], errors="coerce")
            if not np.isfinite(values[name].to_numpy(dtype=float)).all():
                errors.append(f"Non-finite {name}")
        except (TypeError, ValueError):
            errors.append(f"Invalid numeric {name}")
    if len(values) == 5 and all(
        np.isfinite(v.to_numpy(dtype=float)).all() for v in values.values()
    ):
        if (values["volume"] < 0).any():
            errors.append("Negative volume")
        prices = pd.concat(
            [values[k] for k in ("open", "high", "low", "close")], axis=1
        )
        if (prices <= 0).any().any():
            errors.append("Non-positive price")
        if (
            (values["high"] < values["low"])
            | (values["high"] < values["open"])
            | (values["high"] < values["close"])
            | (values["low"] > values["open"])
            | (values["low"] > values["close"])
        ).any():
            errors.append("Inconsistent OHLC")
    return Audit(not errors, tuple(errors), ())
