"""Chronological split with a one-bar forward-label purge."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Split:
    train: tuple[int, ...]
    calibration: tuple[int, ...]
    evaluation: tuple[int, ...]


def chronological(n: int, start: int = 10) -> Split:
    if n - start < 60:
        raise ValueError("Insufficient observations")
    a = int(n * 0.6)
    b = int(n * 0.8)
    return Split(
        tuple(range(start, a - 1)), tuple(range(a, b - 1)), tuple(range(b, n - 1))
    )
