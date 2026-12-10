"""Read-only allowlist and sensitive-reference review. Never prints matched secret text."""
import argparse
import re
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ALLOWED_ROOT={"README.md","AGENTS.md",".gitignore",".gitattributes","pyproject.toml","requirements.lock"}
ALLOWED_DIR={"src","examples","tests","scripts","docs","assets",".github"}
PATTERNS={
    "private identifier": re.compile(r"Algo_" + r"Trading_3\.0|Raleighshire312/Algo_" + r"Trading",re.I),
    "absolute machine path": re.compile(r"[A-Z]:" + r"\\Users\\|/Us" + r"ers/[^/]+/",re.I),
    "credential assignment": re.compile(r"(?i)(api[_-]?key|secret[_-]?key|access[_-]?token)\s*[:=]\s*['\"][^'\"]+"),
}
def review(paths):
    findings=[]
    for rel in paths:
        path=ROOT/rel
        if not path.is_file() or (rel not in ALLOWED_ROOT and rel.split("/")[0] not in ALLOWED_DIR):
            findings.append((rel,"disallowed path")); continue
        if path.suffix in {".pkl",".joblib",".csv",".parquet",".db",".env"}:
            findings.append((rel,"disallowed file type")); continue
        if path.suffix==".png": continue
        data=path.read_text(encoding="utf-8")
        for name,pattern in PATTERNS.items():
            if pattern.search(data): findings.append((rel,name))
    return findings
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--dry-run",action="store_true")
    args=parser.parse_args()
    output=subprocess.check_output(["git","ls-files","--cached","--others","--exclude-standard"],cwd=ROOT,text=True)
    paths=sorted(set(output.splitlines()))
    findings=review(paths)
    print(f"Reviewed {len(paths)} candidate files; {len(findings)} findings")
    for path,reason in findings: print(f"{path}: {reason}")
    return 1 if findings else 0
if __name__=="__main__": raise SystemExit(main())



