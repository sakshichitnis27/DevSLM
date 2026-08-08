from mlx_lm import load, generate

MODEL_NAME = "mlx-community/Qwen2.5-Coder-3B-Instruct-4bit"

print("Loading DevSLM base model...")

model, tokenizer = load(MODEL_NAME)

print("Model ready.")
print("Type q to quit.\n")

while True:
    question = input("DevSLM > ")

    if question.lower() == "q":
        break

    messages = [
        {
            "role": "user",
            "content": question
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
        max_tokens=300,
        verbose=False
    )

    print("\n" + response + "\n")
