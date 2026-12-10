"""Offline demonstration command line."""

import argparse
import json
from pathlib import Path

from .pipeline import run
from .provenance import canonical, digest, manifest
from .scenarios import run_scenarios
from .synthetic import expected_calendar, make_bars


def verify_saved(path: Path) -> None:
    metrics_bytes = (path / "metrics.json").read_bytes().rstrip(b"\r\n")
    metrics = json.loads(metrics_bytes)
    proof = json.loads((path / "manifest.json").read_text())
    config = proof["config"]
    calendar = expected_calendar(config["sessions"])
    bars = make_bars(proof["seed"], config["sessions"])
    input_hash = digest(bars.to_csv(index=False).encode())
    expected = manifest(
        proof["seed"],
        config,
        input_hash,
        metrics,
        Path(__file__).resolve().parent.parent,
    )
    expected["calendar_sha256"] = digest("\n".join(map(str, calendar)).encode())
    if digest(metrics_bytes) != proof["result_sha256"] or expected != proof:
        raise ValueError("Saved artifact provenance mismatch")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="quant-demo")
    sub = parser.add_subparsers(dest="command", required=True)

    holdout = sub.add_parser("run", help="Run the synthetic ML holdout")
    holdout.add_argument("--seed", type=int, default=42)
    holdout.add_argument("--output", type=Path, default=Path("outputs/demo"))

    scenarios = sub.add_parser("scenarios", help="Run fixed engineering scenarios")
    scenarios.add_argument("--output", type=Path, default=Path("outputs/scenarios"))

    verify = sub.add_parser("verify", help="Verify saved synthetic provenance")
    verify.add_argument("--path", type=Path, required=True)

    args = parser.parse_args(argv)
    try:
        if args.command == "run":
            result = run(args.seed, args.output)
            count = result["classification"]["observations"]
            print(f"Synthetic demo complete: {args.output}; evaluation rows={count}")
        elif args.command == "scenarios":
            if args.output.exists():
                raise FileExistsError(f"Output exists: {args.output}")
            result = run_scenarios()
            args.output.mkdir(parents=True)
            (args.output / "scenarios.json").write_bytes(canonical(result) + b"\n")
            print(f"Scripted engineering scenarios complete: {args.output}")
        else:
            verify_saved(args.path)
            print(f"Verified saved provenance: {args.path}")
    except (ValueError, FileExistsError, KeyError, OSError) as error:
        parser.exit(2, f"error: {error}\n")
    return 0
