# Reproducibility

The canonical local environment is Python 3.14. Install pinned dependencies from `requirements.lock`, then install the package without dependency resolution. The manifest records seed, public configuration, input and calendar hashes, source hash, dependency versions, and metrics hash. Output paths are excluded from deterministic hashes.

Run the two CLI commands in fresh output directories, then run `quant-demo verify --path outputs/demo` to check saved metrics against their manifest. Compare `metrics.json` and `manifest.json` for repeated runs in the same frozen environment. PNG bytes can differ across platforms because of font rendering; inspect their data and labels instead.

The local private-to-public mapping is kept outside public Git history. The repository has no broker access or external-data dependency.
