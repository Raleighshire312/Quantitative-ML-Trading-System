# Data validation

Required columns are time, open, high, low, close, and volume. The audit rejects missing columns, duplicate columns or timestamps, naive or unordered times, calendar mismatch, non-finite numeric values, non-positive prices, negative volume, and inconsistent OHLC. It returns errors without filling or changing input. The calendar here is an explicit synthetic business-day index, not an exchange calendar.

