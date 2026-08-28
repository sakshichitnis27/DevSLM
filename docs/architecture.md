# Architecture

```text
error + stack trace + code
            |
            v
     structured prompt
            |
            v
Qwen2.5-Coder-3B 4-bit + optional LoRA adapter
            |
            v
 ROOT CAUSE / EVIDENCE / FIX / CORRECTED CODE
```

Repository mode adds a bounded context-selection stage before inference. It ignores dependency trees, VCS metadata, build outputs, binaries, and virtual environments; ranks source files using error terms and filenames; selects at most eight files; and caps text context at 24,000 characters. This is intentionally understandable retrieval, not a hidden vector database.

The experiment pipeline keeps three concerns separate:

1. `data/` contains chat-format training and validation records.
2. `evaluation/benchmark.jsonl` contains held-out structured cases.
3. Result files preserve model outputs so humans can score root cause, fix, unsupported claims, and conciseness without an external LLM judge.

