from __future__ import annotations

import argparse
from pathlib import Path

from .inference import debug, load_engine
from .repository import select_context


def main() -> None:
    parser = argparse.ArgumentParser(prog="devslm", description="Local software debugging with MLX-LM")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("debug", help="debug an error with optional stack trace and code")
    p.add_argument("--error", required=True)
    p.add_argument("--stacktrace", default="")
    p.add_argument("--code", default="")
    p.add_argument("--model", default=None)
    p.add_argument("--adapter", default=None)
    a = sub.add_parser("analyze", help="select relevant repository files and debug locally")
    a.add_argument("root", type=Path)
    a.add_argument("--error", required=True)
    a.add_argument("--stacktrace", default="")
    a.add_argument("--adapter", default=None)
    args = parser.parse_args()
    query = f"{args.error}\n{args.stacktrace}"
    code = ""
    if args.command == "analyze":
        files, code = select_context(str(args.root), query)
        print("Relevant files: " + (", ".join(files) if files else "none found"))
    model, tokenizer = load_engine(args.model or __import__("devslm").MODEL_NAME, args.adapter)
    result = debug(model, tokenizer, args.error, args.stacktrace, code)
    print(result.text)
    print(f"\n[ generation_seconds={result.elapsed_seconds:.3f} ]")


if __name__ == "__main__":
    main()

