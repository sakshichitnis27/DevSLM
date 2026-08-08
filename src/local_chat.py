from mlx_lm import load, generate

MODEL_NAME = "mlx-community/Qwen2.5-Coder-3B-Instruct-4bit"

print("Loading model...")

model, tokenizer = load(MODEL_NAME)

print("Model loaded successfully.")

TEXT = "Why is this Java code failing?"

token_ids = tokenizer.encode(TEXT, add_special_tokens=False)

print("Original text:")
print(TEXT)

print("\nToken IDs:")
print(token_ids)

print("\nTokens:")
print(tokenizer.convert_ids_to_tokens(token_ids))

print("\nDecoded text:")
print(tokenizer.decode(token_ids))
