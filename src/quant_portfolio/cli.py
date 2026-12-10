import argparse
from pathlib import Path
from .pipeline import run

def main(argv=None):
    parser=argparse.ArgumentParser(prog="quant-demo")
    sub=parser.add_subparsers(dest="command",required=True)
    command=sub.add_parser("run",help="Run the offline synthetic demonstration")
    command.add_argument("--seed",type=int,default=42)
    command.add_argument("--output",type=Path,default=Path("outputs/demo"))
    args=parser.parse_args(argv)
    try:
        result=run(args.seed,args.output)
    except (ValueError,FileExistsError) as exc:
        parser.exit(2,f"error: {exc}\n")
    print(f"Synthetic demo complete: {args.output}; evaluation rows={result['classification']['observations']}")
    return 0

