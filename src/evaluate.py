"""Run MLX-LM on a JSONL benchmark; scoring remains manual by design."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from devslm import MODEL_NAME, SYSTEM_PROMPT
from devslm.inference import load_engine

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--benchmark", default="evaluation/benchmark.jsonl")
    ap.add_argument("--output", required=True)
    ap.add_argument("--model", default=MODEL_NAME)
    ap.add_argument("--adapter")
    ap.add_argument("--max-tokens", type=int, default=300)
    args = ap.parse_args()
    from mlx_lm import generate
    model, tok = load_engine(args.model, args.adapter)
    with open(args.benchmark) as src, open(args.output, "w") as dst:
        for line in src:
            if not line.strip():
                continue
            case = json.loads(line)
            messages = [{"role":"system","content":SYSTEM_PROMPT},{"role":"user","content":case["prompt"]}]
            prompt = tok.apply_chat_template(messages, add_generation_prompt=True)
            response = generate(model, tok, prompt=prompt, max_tokens=args.max_tokens, verbose=False)
            dst.write(json.dumps({**case, "model_response": response}, ensure_ascii=False) + "\n")

if __name__ == "__main__": main()
