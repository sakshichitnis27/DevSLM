<p align="center">
  <img src="assets/devslm-hero.png" alt="DevSLM — Local AI for Software Debugging" width="100%" />
</p>

<h1 align="center">DevSLM</h1>

<p align="center">
  <strong>A private, fully local software-debugging assistant for Apple Silicon.</strong><br/>
  Qwen2.5-Coder 3B · MLX-LM · 4-bit inference · LoRA fine-tuning · held-out evaluation
</p>

<p align="center">
  <a href="https://github.com/sakshichitnis27/DevSLM/actions/workflows/quality.yml"><img src="https://github.com/sakshichitnis27/DevSLM/actions/workflows/quality.yml/badge.svg" alt="Quality checks" /></a>
  <img src="https://img.shields.io/badge/Apple%20Silicon-Local%20Inference-111827" alt="Apple Silicon" />
  <img src="https://img.shields.io/badge/MLX--LM-0.31.3-7c3aed" alt="MLX-LM 0.31.3" />
  <img src="https://img.shields.io/badge/license-MIT-10b981" alt="MIT license" />
</p>

DevSLM accepts an error message, stack trace, and code—or selects bounded context from a repository—and returns a concise diagnosis with `ROOT CAUSE`, `EVIDENCE`, and `FIX`. Inference runs locally after the base model is downloaded: no paid inference API is used.

> [!IMPORTANT]
> DevSLM fine-tunes an existing open-source model. It does not train a 3B model from scratch, and this repository does not redistribute model or adapter weights.

## Demo

```bash
devslm debug \
  --error "NullPointerException at UserService.java:42" \
  --stacktrace "at UserService.getName(UserService.java:42)" \
  --code "User user = repository.findById(id).orElse(null); return user.getName();"
```

```text
ROOT CAUSE:
findById can return an empty Optional. orElse(null) then assigns null to user,
and getName() dereferences it.

EVIDENCE:
The supplied code explicitly converts the empty result to null before getName().

FIX:
Keep the value as Optional or throw a domain-specific not-found exception.
```

## Highlights

- Fully local 4-bit inference with `mlx-community/Qwen2.5-Coder-3B-Instruct-4bit`.
- LoRA/QLoRA-style adapter training on Apple Silicon with reproducible configuration.
- Structured, evidence-first debugging responses designed to discourage speculation.
- Repository-aware mode that ignores dependencies/build artifacts and caps selected context.
- Held-out benchmark across Java, Spring, Python, SQL, Git, Docker, and Linux.
- Human scoring workflow with no external LLM judge and no fabricated metrics.
- Real v1 experiment artifacts, limitations, unit tests, and GitHub Actions checks.

## Architecture

```text
 Error / stack trace / code                 Repository path + error
             |                                      |
             |                              bounded file selection
             |                                      |
             +------------------+-------------------+
                                |
                     structured chat prompt
                                |
             Qwen2.5-Coder-3B-Instruct-4bit
                      + optional LoRA adapter
                                |
                 ROOT CAUSE · EVIDENCE · FIX
```

See [docs/architecture.md](docs/architecture.md) for component boundaries and data flow.

## Measured v1 experiment

| Metric | Measured value |
|---|---:|
| Trainable parameters | 3.326M / 3,085.939M (0.108%) |
| Peak observed memory | 2.502 GB |
| Best reported validation loss | 2.258 at step 30 |
| Final validation loss | 2.581 |
| Prompted-base mean response length | 1,039.5 characters |
| DevSLM v1 mean response length | 312.9 characters |

The adapter made responses approximately 70% shorter, but it did **not** establish an accuracy improvement. Validation loss rose after step 30 and manual inspection found several regressions and unsupported claims. The honest conclusion is that v1 validates the local training/evaluation pipeline and response-format specialization, while a larger curated dataset is required for model-quality claims. Read the full [v1 experiment report](docs/experiment-v1.md) and [model card](MODEL_CARD.md).

## Quick start

Requirements: Apple Silicon Mac, Python 3.10+, and enough disk space for the downloaded base model.

```bash
git clone https://github.com/sakshichitnis27/DevSLM.git
cd DevSLM
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
python scripts/check_data.py
```

The first inference downloads the model through Hugging Face/MLX-LM. Later runs use the local cache.

### Debug a snippet

```bash
devslm debug \
  --error "TypeError: unsupported operand type" \
  --stacktrace "File service.py, line 18" \
  --code "total = price + discount"
```

### Analyze a repository

```bash
devslm analyze ./some-project \
  --error "Connection refused on port 8080" \
  --stacktrace "at Client.connect(Client.java:18)"
```

### Use a local adapter

Adapter weights are intentionally ignored by Git. Train or place one locally, then run:

```bash
devslm debug --adapter adapters/devslm-v1 \
  --error "NullPointerException" \
  --code "return user.getName();"
```

## Train

Inspect the installed interface before any version-sensitive run:

```bash
python -m mlx_lm lora --help
python src/train.py --dry-run
python src/train.py
```

The checked-in v1 configuration uses rank 8, scale 20, eight adapted layers, batch size 1, prompt masking, learning rate `1e-5`, sequence length 1,024, and 50 iterations. The adapter is saved locally under `adapters/devslm-v1/` and excluded from Git.

## Evaluate

```bash
python src/evaluate.py --output evaluation/base_results.jsonl
python src/evaluate.py \
  --adapter adapters/devslm-v1 \
  --output evaluation/devslm_v1_results.jsonl
```

Score each result for root-cause correctness, fix correctness, evidence grounding, and conciseness, then summarize:

```bash
python src/score.py evaluation/manual_scores.jsonl
```

The checked-in v1 benchmark contains 13 held-out cases with preserved outputs. An additional 14-case v2 challenge set expands concurrency, framework proxying, iterator behavior, SQL NULL semantics, safe Git recovery, container lifecycle, and Linux filesystem diagnostics. V2 has not been used for published model-quality claims. Training and all test prompts are checked for exact overlap by `scripts/check_data.py`.

## Test

```bash
python scripts/check_data.py
PYTHONPATH=src python -m unittest discover -s tests -v
python -m compileall -q src scripts tests
```

## Repository layout

```text
DevSLM/
├── assets/              # README artwork
├── configs/             # reproducible LoRA settings
├── data/                # chat-format train/validation splits
├── docs/                # architecture and experiment reports
├── evaluation/          # held-out cases and preserved outputs
├── scripts/             # integrity checks
├── src/devslm/          # installable CLI and local inference
├── tests/               # dependency-light unit tests
├── MODEL_CARD.md
└── pyproject.toml
```

## Roadmap

- Curate 80–150 diverse, evidence-grounded training cases without benchmark leakage.
- Expand validation to 15–25 cases and save checkpoints every five steps.
- Add blinded human scores for base, prompted base, and adapter checkpoints.
- Improve repository ranking with stack-frame and symbol extraction.
- Add reliable throughput and memory benchmarks across quantization variants.

## Responsible use and limitations

DevSLM can produce plausible but incorrect diagnoses. Repository selection is heuristic, manual scoring is subjective, and v1 is intentionally small. Verify fixes through source inspection, tests, and normal code review. Do not use model output as an autonomous production change.

## License

[MIT](LICENSE) © 2026 Sakshi Chitnis
