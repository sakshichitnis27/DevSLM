# Contributing

DevSLM welcomes focused debugging examples, benchmark cases, evaluation tooling, and local-runtime improvements.

## Ground rules

- Never copy a held-out benchmark prompt or an obvious paraphrase into training data.
- Every training response must identify a direct cause, cite only supplied evidence, and propose the smallest defensible fix.
- Do not add generated metrics. Commit only results produced by a recorded run.
- Do not commit model weights, adapters, caches, or virtual environments.
- Add new benchmark cases across category and difficulty, not as near-duplicates.

## Before opening a pull request

```bash
python scripts/check_data.py
python -m unittest discover -s tests -v
python -m compileall -q src scripts tests
```

Describe whether your change affects training, held-out evaluation, inference behavior, or only documentation. If it changes an experiment, include the exact command and environment.

