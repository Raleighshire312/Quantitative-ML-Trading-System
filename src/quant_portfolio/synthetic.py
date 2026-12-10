"""Seeded fictional OHLCV data and an independent synthetic calendar."""

import numpy as np
import pandas as pd

START = "2020-01-01"


def expected_calendar(sessions: int, start: str = START) -> pd.DatetimeIndex:
    if sessions < 1:
        raise ValueError("sessions must be positive")
    return pd.bdate_range(start, periods=sessions, tz="UTC")


def make_bars(seed: int = 42, sessions: int = 900) -> pd.DataFrame:
    if sessions < 80:
        raise ValueError("At least 80 sessions are required")
    rng = np.random.default_rng(seed)
    dates = expected_calendar(sessions)
    noise = rng.normal(0, 0.007, sessions)
    latent = np.sin(np.arange(sessions) / 31) * 0.002
    close = 100 * np.exp(np.cumsum(noise + latent))
    opening = close * np.exp(rng.normal(0, 0.001, sessions))
    spread = np.abs(rng.normal(0.004, 0.001, sessions))
    return pd.DataFrame(
        {
            "time": dates,
            "open": opening,
            "high": np.maximum(opening, close) * (1 + spread),
            "low": np.minimum(opening, close) * (1 - spread),
            "close": close,
            "volume": rng.integers(1000, 9000, sessions),
        }
    )
