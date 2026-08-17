"""Run the original smoke set with the concise system prompt, into a new file."""
import argparse, json
from devslm import MODEL_NAME, SYSTEM_PROMPT
from devslm.inference import load_engine

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--input',default='evaluation/baseline.jsonl'); ap.add_argument('--output',default='evaluation/prompted_results.jsonl'); ap.add_argument('--model',default=MODEL_NAME); args=ap.parse_args()
    from mlx_lm import generate
    model,tok=load_engine(args.model)
    with open(args.input) as src, open(args.output,'w') as dst:
        for line in src:
            if not line.strip():
                continue
            case=json.loads(line); messages=[{'role':'system','content':SYSTEM_PROMPT},{'role':'user','content':case['prompt']}]
            prompt=tok.apply_chat_template(messages,add_generation_prompt=True)
            response=generate(model,tok,prompt=prompt,max_tokens=250,verbose=False)
            dst.write(json.dumps({**case,'model_response':response})+'\n')
if __name__=='__main__': main()
