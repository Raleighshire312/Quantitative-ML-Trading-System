"""Immutable public demonstration contracts."""

from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class Intent:
    time_index: int
    target: Literal[0, 1]
    probability: float


@dataclass(frozen=True)
class RiskDecision:
    approved: bool
    reason: str
    intent: Intent | None


@dataclass(frozen=True)
class Fill:
    time_index: int
    side: Literal["BUY", "SELL"]
    quantity: int
    reference_price: float
    executed_price: float
    commission: float
    slippage_cost: float
