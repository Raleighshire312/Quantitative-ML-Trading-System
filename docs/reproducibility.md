# Reproducibility

Run `quant-demo run --seed 42 --output outputs/demo` in a fresh environment. The manifest records seed, public configuration, source and input hashes, dependency versions, and canonical metrics hash. Output paths are excluded from the manifest. The checked-in assets were generated with the same command. A local source-to-public mapping, if maintained, stays outside public Git history and requires separate private backup.

