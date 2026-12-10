# Architecture and decision flow

The package follows calendar + fictional observations → read-only audit → causal features → training → separate calibration → untouched evaluation → immutable risk decision → offline execution → evidence. The CLI orchestrates without broker access.

A risk decision binds an immutable `Intent(time_index, target, probability)`. `execute` checks approval and exact intent equality before mutating the local simulated cash and holding. A denial is recorded and has no fill. Terminal liquidation uses the same execution function. The scripted scenario CLI exercises both paths.

The simulation accepts one-unit long or cash targets. An entry decision formed on completed bar `t` may fill at observed open `t+1`. Equity for that observation marks the resulting holding at that bar's close. The final position is liquidated at the last observed close under an explicit synthetic convention.
