import math
from .contracts import Intent, RiskDecision


def decide(
    intent: Intent, *, price: float, cash: float, holding: int, fresh: bool
) -> RiskDecision:
    if not math.isfinite(intent.probability) or not 0 <= intent.probability <= 1:
        return RiskDecision(False, "invalid probability", intent)
    if intent.target not in (0, 1) or holding not in (0, 1):
        return RiskDecision(False, "position limit", intent)
    if (
        not fresh
        or not math.isfinite(price)
        or price <= 0
        or not math.isfinite(cash)
        or cash < 0
    ):
        return RiskDecision(False, "invalid or stale state", intent)
    if intent.target == 1 and holding == 0 and cash < price:
        return RiskDecision(False, "insufficient cash", intent)
    return RiskDecision(True, "approved", intent)
