from mlx_lm import load, generate

MODEL_NAME = "mlx-community/Qwen2.5-Coder-3B-Instruct-4bit"

print("Loading model...")

model, tokenizer = load(MODEL_NAME)

QUESTION = """
Why can this Java code throw a NullPointerException?

User user = repository.findById(id).orElse(null);
return user.getName();
"""

messages = [
    {
        "role": "user",
        "content": QUESTION
    }
]

prompt = tokenizer.apply_chat_template(
    messages,
    add_generation_prompt=True
)

response = generate(
    model,
    tokenizer,
    prompt=prompt,
    max_tokens=200,
    verbose=False
)

print("\nDevSLM response:")
print(response)
