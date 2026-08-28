# Experiment v1

## Question

Can a very small LoRA experiment teach a 4-bit Qwen2.5-Coder 3B model to answer debugging questions more concisely and in a consistent evidence-first format?

## Configuration

The run used MLX-LM 0.31.3, rank 8, scale 20, the final eight transformer layers, batch size 1, learning rate 1e-5, prompt masking, sequence length 1,024, and 50 iterations.

## Measured training behavior

| Metric | Value |
|---|---:|
| Trainable parameters | 3.326M (0.108%) |
| Peak observed memory | 2.502 GB |
| Initial validation loss | 3.434 |
| Best reported validation loss | 2.258 at step 30 |
| Final validation loss | 2.581 |
| Final training loss | 0.335 |

Validation loss rose after step 30 while training loss continued falling, indicating overfitting on the eight-example training set.

## Held-out observations

| Observation | Prompted base | DevSLM v1 |
|---|---:|---:|
| Cases generated | 13 | 13 |
| Mean response characters | 1,039.5 | 312.9 |
| Median response characters | 962 | 290 |

DevSLM v1 is approximately 70% shorter on this benchmark. That is a real formatting/conciseness result, not an accuracy claim. Manual inspection found good answers for Spring binding and Python async behavior, but regressions on SQL outer-join semantics and Docker layer caching. Some answers invented evidence such as stack-trace locations, process IDs, or timing details.

## Decision

Keep v1 as a reproducible pipeline milestone. Do not train it longer. A v2 experiment should use substantially more curated examples, stronger negative examples for unsupported claims, a larger validation split, checkpoints every five steps, and blinded manual scoring.

