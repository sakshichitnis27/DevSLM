# DevSLM

DevSLM is a local software-debugging assistant built around `mlx-community/Qwen2.5-Coder-3B-Instruct-4bit` and MLX-LM. The project is designed for Apple Silicon and keeps inference, training, evaluation, and repository context local after the model has been downloaded.

This project fine-tunes an existing open-source coding model with LoRA/QLoRA-style adapters; it does not train a 3B model from random weights.

## What is included

- Original progression scripts in `src/local_chat.py`, `src/generate_once.py`, and `src/devslm_chat.py`.
- Original five-case smoke baseline in `evaluation/baseline.jsonl` and its preserved outputs in `evaluation/baseline_results.jsonl`.
- A separate prompted baseline runner: `src/prompted_baseline.py`.
- A held-out 14-case benchmark spanning Java, Spring, Python, SQL, Git, Docker, and Linux, with difficulty and structured expected fixes.
- Small chat-format training/validation splits under `data/`. Held-out benchmark prompts are not copied into training data.
- Manual scoring in `src/score.py`; no external LLM judge and no fabricated scores.
- Local CLI: `python -m devslm debug ...` and repository-aware `python -m devslm analyze ...`.
- Reproducible LoRA configuration in `configs/lora.yaml`, plus latency measurement in `src/benchmark.py`.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m mlx_lm --help
python scripts/check_data.py
```

MLX-LM is Apple-Silicon-specific. The training wrapper intentionally prints the command and relies on the installed version's help rather than assuming all CLI flags are stable.

## Local debugging

```bash
PYTHONPATH=src python -m devslm debug \
  --error 'NullPointerException at UserService.java:42' \
  --stacktrace 'at UserService.getName(UserService.java:42)' \
  --code 'User user = repository.findById(id).orElse(null); return user.getName();'

PYTHONPATH=src python -m devslm analyze ./some-project \
  --error 'Connection refused on port 8080' \
  --stacktrace 'at Client.connect(Client.java:18)'
```

Repository analysis ignores `.git`, virtual environments, dependency directories, build outputs, binaries, and unrelated text files. It ranks a small set of files by query matches and caps context size.

## Training and evaluation

Inspect the installed MLX-LM version before training:

```bash
python -m mlx_lm lora --help
PYTHONPATH=src python src/train.py --dry-run
PYTHONPATH=src python src/train.py
```

The intended first run uses rank 8, scale 20, 8 LoRA layers, batch size 1, learning rate `1e-5`, prompt masking, and 50 iterations. Record the actual MLX-LM logs, adapter path, training time, and validation loss in a run note; this repository does not claim results until a run is completed. Because the starter dataset is deliberately small, treat this as a pipeline experiment and expand the training set before making model-quality claims.

Run held-out evaluation separately for each model/adaptor and save different output files:

```bash
PYTHONPATH=src python src/evaluate.py --output evaluation/base_results.jsonl
PYTHONPATH=src python src/evaluate.py --adapter adapters/devslm-v1 --output evaluation/devslm_v1_results.jsonl
```

Annotate each response with `root_cause_correct`, `fix_correct`, `unsupported_claims`, and `conciseness` (0 or 1), then summarize:

```bash
PYTHONPATH=src python src/score.py evaluation/manual_scores.jsonl
```

`unsupported_claims=1` means the response stayed within the supplied evidence. Keep scoring policy and results with the experiment. Do not compare or advertise models using unrun experiments.

## Performance

```bash
PYTHONPATH=src python src/benchmark.py --output evaluation/benchmark_results.jsonl
```

The script records model/adaptor, generation and wall-clock time, and response length. It does not invent tokens/second or memory numbers when the runtime does not expose reliable counters.

## Limitations

The dataset is intentionally small and is a first local fine-tuning experiment, not a production benchmark. Manual scoring is subjective and should be performed blind where possible. Repository context selection is heuristic. Results depend on MLX-LM version, sampling settings, Apple Silicon hardware, and the exact adapter run. The model can still be wrong; users should verify suggested fixes and run tests.
