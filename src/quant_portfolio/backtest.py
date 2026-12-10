"""One-unit educational simulator. Decisions at t fill at t+1 open."""
import math
import numpy as np
from .contracts import Intent, Fill
from .risk_controls import decide

def _sharpe(equity, initial):
    returns = np.diff(np.r_[initial, equity]) / np.r_[initial, equity[:-1]]
    if len(returns) < 2 or np.std(returns, ddof=1) == 0: return None
    return float(np.mean(returns) / np.std(returns, ddof=1) * np.sqrt(252))

def simulate(bars, indices, probabilities, *, initial_cash=1000.0, fee=0.02, slippage=0.0001, policy=True):
    if len(indices) != len(probabilities) or not all(math.isfinite(x) and 0 <= x <= 1 for x in probabilities):
        raise ValueError("Invalid probability alignment")
    cash, holding, fills, equity = float(initial_cash), 0, [], []
    for idx, p in zip(indices, probabilities):
        next_idx = idx + 1
        if next_idx >= len(bars): raise ValueError("No later observed open")
        row = bars.iloc[next_idx]
        target = int(p > .5) if policy else 1
        decision = decide(Intent(idx, target, float(p)), price=float(row.open)*(1+slippage)+fee,
                          cash=cash, holding=holding, fresh=True)
        if decision.approved and target != holding:
            if target:
                price = float(row.open)*(1+slippage); cash -= price+fee; side="BUY"; holding=1
            else:
                price = float(row.open)*(1-slippage); cash += price-fee; side="SELL"; holding=0
            fills.append(Fill(next_idx,side,1,price,fee))
        equity.append(cash+holding*float(row.close))
    if holding:
        idx=indices[-1]+1; price=float(bars.iloc[idx].close)*(1-slippage); cash += price-fee
        fills.append(Fill(idx,"SELL",1,price,fee)); holding=0; equity[-1]=cash
    values=np.asarray(equity,float); peaks=np.maximum.accumulate(np.r_[initial_cash,values])[1:]
    return {"equity": values.tolist(), "return": float(values[-1]/initial_cash-1),
            "drawdown": float(np.min(values/peaks-1)), "sharpe": _sharpe(values,initial_cash),
            "trade_count": sum(f.side=="BUY" for f in fills), "costs": float(sum(f.fee for f in fills)),
            "terminal_holding": holding, "fills": [f.__dict__ for f in fills]}

