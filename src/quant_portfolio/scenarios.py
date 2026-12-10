"""Fixed engineering scenarios; scripted probabilities are not model predictions."""

from dataclasses import asdict
import math
import pandas as pd
from .contracts import Intent
from .risk_controls import decide
from .backtest import execute


def run_scenarios():
    cases = [
        ("approved entry", Intent(0, 1, 0.8), 10.0, 100.0, 0, True),
        ("insufficient cash", Intent(0, 1, 0.8), 10.0, 1.0, 0, True),
        ("stale observation", Intent(0, 1, 0.8), 10.0, 100.0, 0, False),
        ("invalid probability", Intent(0, 1, float("nan")), 10.0, 100.0, 0, True),
        ("position limit", Intent(0, 1, 0.8), 10.0, 100.0, 2, True),
    ]
    results = []
    for name, intent, price, cash, holding, fresh in cases:
        decision = decide(
            intent, price=price * 1.001 + 0.02, cash=cash, holding=holding, fresh=fresh
        )
        fill = None
        if decision.approved:
            cash, holding, fill = execute(
                decision,
                intent,
                index=1,
                reference=price,
                cash=cash,
                holding=holding,
                fee=0.02,
                slippage=0.001,
            )
        results.append(
            {
                "scenario": name,
                "intent": {
                    "time_index": intent.time_index,
                    "target": intent.target,
                    "probability": intent.probability
                    if math.isfinite(intent.probability)
                    else None,
                },
                "approved": decision.approved,
                "reason": decision.reason,
                "fill": asdict(fill) if fill else None,
                "cash": cash,
                "holding": holding,
            }
        )
    bars = pd.DataFrame({"open": [10.0, 10.0, 12.0], "close": [10.0, 11.0, 12.0]})
    from .backtest import simulate

    reconciled = simulate(
        bars, (0, 1), (0.8, 0.1), initial_cash=100.0, fee=0.02, slippage=0.001
    )
    return {
        "synthetic": True,
        "scripted_probabilities": True,
        "cases": results,
        "accounting_fixture": reconciled,
    }
