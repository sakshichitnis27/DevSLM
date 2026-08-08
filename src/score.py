"""Summarize human scores. Input rows must contain 0/1 fields for each criterion."""
import argparse, json

FIELDS = ("root_cause_correct", "fix_correct", "unsupported_claims", "conciseness")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scores", help="JSONL manually annotated with the four score fields")
    args = ap.parse_args()
    rows = [json.loads(line) for line in open(args.scores) if line.strip()]
    if not rows: raise SystemExit("No score rows found")
    print(f"cases: {len(rows)}")
    for field in FIELDS:
        values = [float(row[field]) for row in rows]
        print(f"{field}: {sum(values)/len(values):.3f} ({sum(values):g}/{len(values)})")

if __name__ == "__main__": main()

