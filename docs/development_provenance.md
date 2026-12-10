# Development provenance and learning

This is an independently written educational showcase related to a larger private research project. It contains no private source, trained model, dataset, trading rule, or Git history. AI tools assisted implementation, tests, and documentation. The owner selected the project objective, separate repository boundary, synthetic-data scope, and public review requirements. This record does not claim that every line was manually written or independently reviewed by the owner.

The first public implementation revealed two engineering problems during review: its pipeline derived the expected calendar from observed rows, and its reported costs named only commissions despite fill-price slippage. The second version uses independent expectations and reconciles both cost components. The unchanged ML holdout also shows a worse calibrated Brier score and no policy trades. Recording these findings is part of the project's evaluation practice.

A reviewer can inspect the code and tests to assess these decisions. Real-market research and deployment remain outside this repository.
