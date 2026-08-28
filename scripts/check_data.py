"""Fail fast on malformed JSONL and exact prompt leakage across splits."""
import json, sys
from pathlib import Path

def load(path):
    rows=[]
    for n,line in enumerate(open(path),1):
        if not line.strip():
            raise SystemExit(f"{path}:{n}: blank lines are not supported by MLX-LM")
        try: rows.append(json.loads(line))
        except json.JSONDecodeError as e: raise SystemExit(f"{path}:{n}: {e}")
    return rows

root=Path(__file__).parents[1]
train=load(root/"data/train.jsonl"); valid=load(root/"data/valid.jsonl")
test=[]
for benchmark in sorted((root/"evaluation").glob("benchmark*.jsonl")):
    test.extend(load(benchmark))
train_prompts={r["messages"][1]["content"].strip().lower() for r in train+valid}
test_prompts={r["prompt"].strip().lower() for r in test}
overlap=train_prompts & test_prompts
if overlap: raise SystemExit(f"exact prompt leakage: {overlap}")
ids=[r["id"] for r in test]
if len(ids) != len(set(ids)): raise SystemExit("duplicate held-out benchmark IDs")
print(f"OK: train={len(train)}, valid={len(valid)}, held_out={len(test)}, exact_overlap=0")
