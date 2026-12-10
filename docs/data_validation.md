# Data validation

The expected calendar is constructed independently from a declared synthetic start and session count. It is a UTC business-day sequence and does not model exchange holidays. The OHLCV audit rejects missing or duplicated columns, empty input, invalid or naive timestamps, duplicates, reordering, calendar gaps, nonnumeric or non-finite values, non-positive prices, negative volume, and inconsistent high/low bounds.

The audit returns an immutable finding object and does not fill or change observations. The pipeline stops before feature computation when the audit fails. `examples/data_quality_failures.py` shows four rejected fixtures.
