# Methodology

The synthetic generator creates fictional daily OHLCV observations. Features use completed current and prior bars. A one-bar forward label asks whether the next close exceeds the current close. The label at each training or calibration boundary is purged. Preprocessing and logistic regression fit on training observations; sigmoid calibration fits on the later calibration interval. Evaluation is untouched and reported once. A separate expanding-window example illustrates disjoint test windows.

A decision from completed bar t can fill at t+1 open. Fees and slippage are illustrative. Every evaluation session contributes to equity. First-session return is relative to initial cash. Daily Sharpe uses zero risk-free rate, sample standard deviation, and sqrt(252); it is undefined with insufficient observations or zero variance. Synthetic results do not imply real-market performance.

