"""Review approved paths and Git content without printing matched sensitive values."""

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWLIST = ROOT / "release-allowlist.txt"
DENIED_SUFFIXES = {".pkl", ".joblib", ".csv", ".parquet", ".db", ".env"}
PATTERNS = {
    "private identifier": re.compile(
        r"Algo_" + r"Trading_3\.0|Raleighshire312/Algo_" + r"Trading", re.I
    ),
    "machine path": re.compile(r"[A-Z]:" + r"\\Users\\|/Us" + r"ers/[^/]+/", re.I),
    "credential assignment": re.compile(
        r"(?i)(api[_-]?key|secret[_-]?key|access[_-]?token)\s*[:=]\s*['\"][^'\"]+"
    ),
    "personal email": re.compile(
        r"[A-Z0-9._%+-]+@(?!users\.noreply\.github\.com)[A-Z0-9.-]+\.[A-Z]{2,}", re.I
    ),
}


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=ROOT)


def approved_paths() -> set[str]:
    return {
        line
        for line in ALLOWLIST.read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")
    }


def check_blob(path: str, content: bytes, approved: set[str]) -> list[tuple[str, str]]:
    findings = []
    if path not in approved:
        findings.append((path, "path not in explicit allowlist"))
    if Path(path).suffix.lower() in DENIED_SUFFIXES:
        findings.append((path, "disallowed file type"))
    if path.endswith(".png"):
        if not content.startswith(b"\x89PNG\r\n\x1a\n"):
            findings.append((path, "invalid PNG"))
        return findings
    if b"\x00" in content:
        findings.append((path, "unexpected binary content"))
        return findings
    try:
        data = content.decode("utf-8")
    except UnicodeDecodeError:
        return findings + [(path, "invalid UTF-8")]
    for name, pattern in PATTERNS.items():
        if pattern.search(data):
            findings.append((path, name))
    return findings


def review(paths):
    approved = approved_paths()
    result = []
    for path in paths:
        full = ROOT / path
        if not full.is_file() or full.is_symlink():
            result.append((path, "missing file or symlink"))
            continue
        result.extend(check_blob(path, full.read_bytes(), approved))
    return result


def history_findings(approved: set[str]) -> list[tuple[str, str]]:
    findings = []
    for line in git("rev-list", "--objects", "--all").decode().splitlines():
        sha, _, path = line.partition(" ")
        if not path or git("cat-file", "-t", sha).strip() != b"blob":
            continue
        findings.extend(check_blob(path, git("cat-file", "blob", sha), approved))
    return findings


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="read-only review")
    args = parser.parse_args()
    approved = approved_paths()
    working = set(
        git("ls-files", "--cached", "--others", "--exclude-standard")
        .decode()
        .splitlines()
    )
    findings = review(sorted(working))
    staged = git("diff", "--cached", "--name-only").decode().splitlines()
    for path in staged:
        blob = git("show", ":" + path)
        findings.extend(check_blob(path, blob, approved))
    findings.extend(history_findings(approved))
    print(
        f"Reviewed {len(working)} current files, {len(staged)} staged files, and Git history; {len(findings)} findings"
    )
    for path, reason in findings:
        print(f"{path}: {reason}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
