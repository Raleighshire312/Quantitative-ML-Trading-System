# Architecture

The package has one-way dependencies: synthetic input → audit → features → splits → model and calibrator → evaluation → immutable risk decision → offline simulation → report. The CLI only orchestrates this flow. Audit functions return findings without modifying bars. No component connects to a broker or external data service.

