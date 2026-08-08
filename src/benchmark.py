"""Measure local generation latency; throughput is reported only if token counts are available."""
import argparse, json, time
from pathlib import Path
from devslm import MODEL_NAME
from devslm.inference import debug, load_engine

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--error", default="NullPointerException when calling user.getName()")
    ap.add_argument("--code", default="User user = repository.findById(id).orElse(null); return user.getName();")
    ap.add_argument("--model", default=MODEL_NAME)
    ap.add_argument("--adapter")
    ap.add_argument("--output", default="evaluation/benchmark_results.jsonl")
    args = ap.parse_args()
    model, tok = load_engine(args.model, args.adapter)
    start = time.perf_counter(); result = debug(model, tok, args.error, code=args.code); total = time.perf_counter() - start
    row = {"model":args.model, "adapter":args.adapter, "generation_seconds":result.elapsed_seconds, "wall_seconds":total, "response_characters":len(result.text)}
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    with open(args.output, "w") as f: f.write(json.dumps(row) + "\n")
    print(json.dumps(row, indent=2))

if __name__ == "__main__": main()

