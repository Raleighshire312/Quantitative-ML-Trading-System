from quant_portfolio.synthetic import make_bars
from quant_portfolio.data_quality import audit_bars

bars = make_bars(sessions=80)
calendar = bars.time
cases = {}
cases["missing session"] = bars.drop(index=4).reset_index(drop=True)
cases["duplicate timestamp"] = bars.assign(
    time=bars.time.where(bars.index != 4, bars.time.iloc[3])
)
cases["invalid price"] = bars.assign(open=bars.open.where(bars.index != 4, -1))
cases["non-finite volume"] = bars.assign(
    volume=bars.volume.astype(float).where(bars.index != 4, float("nan"))
)
for name, frame in cases.items():
    print(name, audit_bars(frame, calendar).errors)
