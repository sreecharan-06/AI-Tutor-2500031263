# demonstrate GPT-2 tokenization, token IDs and attention mask

try:
    from transformers import AutoTokenizer
except ModuleNotFoundError as exc:
    if exc.name == "transformers":
        raise SystemExit(
            "Missing dependency 'transformers'. From the project root, run:\n"
            "  python -m pip install -r backend/tokenization/requirements-demo15.txt"
        ) from None
    raise

tokenizer = AutoTokenizer.from_pretrained("gpt2")

text = input("Enter a sentence: ") or "What is artificial intelligence?"

encoded_input = tokenizer(text, return_tensors="pt", add_special_tokens=True)

token_ids = encoded_input["input_ids"]

tokens = tokenizer.convert_ids_to_tokens(token_ids[0])

# value 1 indicates the actual token and 0 indicates padding token
attention_mask = encoded_input["attention_mask"]

print("Original Sentence:", text)
print("number of tokens:", len(tokens))
print("Tokens:", tokens)
print("Token IDs:", token_ids[0])
print("Attention Mask:", attention_mask[0])
