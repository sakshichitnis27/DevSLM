# DevSLM v1 Model Card

## Model

- Base: `mlx-community/Qwen2.5-Coder-3B-Instruct-4bit`
- Runtime: MLX-LM 0.31.3
- Adaptation: LoRA over a 4-bit quantized base model
- Hardware: Apple Silicon Mac with 24 GB unified memory
- Intended task: concise, evidence-grounded software debugging

DevSLM does not train Qwen from scratch and does not redistribute the base model or adapter weights in this repository.

## Training run

- Training examples: 8
- Validation examples: 3
- LoRA rank: 8
- LoRA scale: 20
- Adapted transformer layers: 8
- Trainable parameters: 3.326M / 3,085.939M (0.108%)
- Batch size: 1
- Learning rate: 1e-5
- Iterations: 50
- Peak observed memory: 2.502 GB
- Best reported validation loss: 2.258 at iteration 30
- Final validation loss: 2.581
- Final training loss: 0.335

The widening train/validation gap after iteration 30 is evidence of overfitting. This adapter is a reproducible first experiment, not proof of improved debugging accuracy.

## Evaluation

The held-out v1 benchmark contains 13 cases across Java, Spring, Python, SQL, Git, Docker, and Linux. Fine-tuning reduced mean response length from 1,039.5 to 312.9 characters (about 70%), but manual inspection found accuracy regressions and unsupported evidence in some responses. See `docs/experiment-v1.md`.

## Appropriate use

Use DevSLM to generate debugging hypotheses and small candidate fixes locally. Verify every suggestion with source inspection and tests. Do not use it as an autonomous production-change system or as a substitute for security, medical, legal, or safety review.

