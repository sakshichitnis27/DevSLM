"""MLX-LM integration kept behind a small, testable interface."""
from __future__ import annotations

from dataclasses import dataclass
from time import perf_counter

from . import MODEL_NAME, SYSTEM_PROMPT


@dataclass
class Generation:
    text: str
    elapsed_seconds: float


def load_engine(model_name: str = MODEL_NAME, adapter_path: str | None = None):
    try:
        from mlx_lm import load
    except ImportError as exc:
        raise RuntimeError("MLX-LM is not installed. Run: python -m pip install -r requirements.txt") from exc
    kwargs = {"adapter_path": adapter_path} if adapter_path else {}
    return load(model_name, **kwargs)


def debug(model, tokenizer, error: str, stacktrace: str = "", code: str = "", max_tokens: int = 300) -> Generation:
    from mlx_lm import generate

    parts = [f"ERROR:\n{error.strip()}"]
    if stacktrace.strip():
        parts.append(f"STACK TRACE:\n{stacktrace.strip()}")
    if code.strip():
        parts.append(f"CODE:\n{code.strip()}")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": "\n\n".join(parts)}]
    prompt = tokenizer.apply_chat_template(messages, add_generation_prompt=True)
    started = perf_counter()
    text = generate(model, tokenizer, prompt=prompt, max_tokens=max_tokens, verbose=False)
    return Generation(text=text, elapsed_seconds=perf_counter() - started)

