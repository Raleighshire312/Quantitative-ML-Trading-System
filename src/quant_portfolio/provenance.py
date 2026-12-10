"""Canonical hashes and environment identity for synthetic evidence."""

import hashlib
import json
import platform
from importlib.metadata import version
from pathlib import Path


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical(value) -> bytes:
    return json.dumps(
        value, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode()


def manifest(seed, config, input_hash, result, source_root: Path):
    files = sorted((source_root / "quant_portfolio").glob("*.py"))
    code = digest(
        b"".join(
            p.name.encode() + p.read_bytes().replace(b"\r\n", b"\n") for p in files
        )
    )
    lock_path = Path(__file__).with_name("_requirements.lock")
    return {
        "schema_version": 2,
        "seed": seed,
        "config": config,
        "input_sha256": input_hash,
        "result_sha256": digest(canonical(result)),
        "code_sha256": code,
        "lock_sha256": digest(lock_path.read_bytes().replace(b"\r\n", b"\n")),
        "python_version": platform.python_version(),
        "platform": platform.system(),
        "dependencies": {
            name: version(name)
            for name in ("numpy", "pandas", "scikit-learn", "matplotlib")
        },
    }
