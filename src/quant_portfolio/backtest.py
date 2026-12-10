"""One-unit offline simulator; completed-bar intents fill at a later open."""

from dataclasses import asdict
import math
import numpy as np
from .contracts import Intent, RiskDecision, Fill
from .risk_controls import decide

SCHEMA_VERSION = 2


def execute(
    decision: RiskDecision,
    intent: Intent,
    *,
    index: int,
    reference: float,
    cash: float,
    holding: int,
    fee: float,
    slippage: float,
):
    """Apply exactly one approved, matching intent to a synthetic account."""
    if not decision.approved or decision.intent != intent:
        raise ValueError("Execution requires a matching approved risk decision")
    if intent.target == holding:
        return cash, holding, None
    side = "BUY" if intent.target == 1 else "SELL"
    executed = reference * (1 + slippage if side == "BUY" else 1 - slippage)
    slip_cost = abs(executed - reference)
    if side == "BUY":
        if cash < executed + fee:
            raise ValueError("Insufficient cash at execution")
        cash -= executed + fee
        holding = 1
    else:
        if holding != 1:
            raise ValueError("No position to sell")
        cash += executed - fee
        holding = 0
    return cash, holding, Fill(index, side, 1, reference, executed, fee, slip_cost)


def _sharpe(equity: np.ndarray, initial: float):
    prior = np.r_[initial, equity[:-1]]
    returns = (equity - prior) / prior
    if len(returns) < 2:
        return None
    std = float(np.std(returns, ddof=1))
    return None if std == 0 else float(np.mean(returns) / std * np.sqrt(252))


def simulate(
    bars,
    indices,
    probabilities,
    *,
    initial_cash=1000.0,
    fee=0.02,
    slippage=0.0001,
    policy=True,
):
    """Return serializable schema-v2 evidence, including denial trace and cost components."""
    indices = tuple(indices)
    probabilities = tuple(probabilities)
    if not all(math.isfinite(x) and x >= 0 for x in (initial_cash, fee, slippage)):
        raise ValueError("Cash and costs must be finite and non-negative")
    if (
        initial_cash <= 0
        or slippage >= 1
        or not indices
        or len(indices) != len(probabilities)
    ):
        raise ValueError("Invalid account or observation alignment")
    if any(not isinstance(i, int) or i < 0 or i + 1 >= len(bars) for i in indices):
        raise ValueError("Invalid bar index")
    if any(b != a + 1 for a, b in zip(indices, indices[1:])):
        raise ValueError("Indices must be consecutive and ordered")
    if any(not math.isfinite(p) or not 0 <= p <= 1 for p in probabilities):
        raise ValueError("Invalid probabilities")
    cash, holding = float(initial_cash), 0
    fills: list[Fill] = []
    equity: list[float] = []
    decisions: list[dict] = []
    exposure = 0
    for idx, probability in zip(indices, probabilities):
        fill_index = idx + 1
        row = bars.iloc[fill_index]
        reference = float(row.open)
        mark = float(row.close)
        if not all(math.isfinite(x) and x > 0 for x in (reference, mark)):
            raise ValueError("Invalid market price")
        target = int(probability > 0.5) if policy else 1
        intent = Intent(idx, target, float(probability))
        required_cash = reference * (1 + slippage) + fee
        decision = decide(
            intent, price=required_cash, cash=cash, holding=holding, fresh=True
        )
        decisions.append(
            {
                "time_index": idx,
                "target": target,
                "approved": decision.approved,
                "reason": decision.reason,
            }
        )
        if decision.approved:
            cash, holding, fill = execute(
                decision,
                intent,
                index=fill_index,
                reference=reference,
                cash=cash,
                holding=holding,
                fee=fee,
                slippage=slippage,
            )
            if fill is not None:
                fills.append(fill)
        exposure += holding
        equity.append(cash + holding * mark)
    if holding:
        index = indices[-1] + 1
        reference = float(bars.iloc[index].close)
        intent = Intent(index, 0, 0.0)
        decision = decide(
            intent, price=reference, cash=cash, holding=holding, fresh=True
        )
        if not decision.approved:
            raise ValueError("Terminal liquidation denied")
        cash, holding, fill = execute(
            decision,
            intent,
            index=index,
            reference=reference,
            cash=cash,
            holding=holding,
            fee=fee,
            slippage=slippage,
        )
        fills.append(fill)
        equity[-1] = cash
    values = np.asarray(equity, float)
    peaks = np.maximum.accumulate(np.r_[initial_cash, values])[1:]
    commission = float(sum(f.commission for f in fills))
    slippage_cost = float(sum(f.slippage_cost for f in fills))
    return {
        "schema_version": SCHEMA_VERSION,
        "equity": values.tolist(),
        "return": float(values[-1] / initial_cash - 1),
        "drawdown": float(np.min(values / peaks - 1)),
        "sharpe": _sharpe(values, initial_cash),
        "trade_count": sum(f.side == "BUY" for f in fills),
        "exposure": exposure / len(indices),
        "commission_cost": commission,
        "slippage_cost": slippage_cost,
        "total_execution_cost": commission + slippage_cost,
        "terminal_cash": cash,
        "terminal_holding": holding,
        "fills": [asdict(f) for f in fills],
        "decisions": decisions,
    }
