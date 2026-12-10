# Risk and safety

The public simulator contains no broker interface. Intent, risk decision, and fill are frozen data records. The risk function rejects invalid probabilities, targets, holdings, stale state, invalid prices, and insufficient cash. The execution function requires a matching approved decision; a caller cannot convert a denial into a fill by changing the intent.

A one-unit position limit and 0.5 probability boundary are illustrative public choices. The scenarios command records approval, denial reasons, fills, and account state. It does not present scripted probabilities as model output.
