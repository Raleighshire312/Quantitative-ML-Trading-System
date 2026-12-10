import hashlib
import json
from importlib.metadata import version
from pathlib import Path

def digest(data: bytes) -> str: return hashlib.sha256(data).hexdigest()
def canonical(value) -> bytes: return json.dumps(value,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def manifest(seed, config, input_hash, result, source_root: Path):
    files=sorted((source_root/"quant_portfolio").glob("*.py"))
    code=digest(b"".join(p.name.encode()+p.read_bytes() for p in files))
    return {"seed":seed,"config":config,"input_sha256":input_hash,"result_sha256":digest(canonical(result)),
            "code_sha256":code,"dependencies":{p:version(p) for p in ("numpy","pandas","scikit-learn","matplotlib")}}

