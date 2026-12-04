"""Lab 2.1: See text the way an LLM sees it: as tokens (numbers)."""
import tiktoken

for name in ("cl100k_base", "o200k_base"):        # tokenizers used by well-known GPT models
    enc = tiktoken.get_encoding(name)
    text = "An orange orchard"
    ids = enc.encode(text)
    pieces = [enc.decode([i]) for i in ids]
    print(f"{name:12} {text!r} -> ids {ids} -> pieces {pieces}")

enc = tiktoken.get_encoding("o200k_base")
samples = {
    "English": "Security is a process, not a product.",
    "Code": "for i in range(10): print(i)",
    "Rare word": "Pneumonoultramicroscopicsilicovolcanoconiosis",
    "Yoruba": "Ẹ ku aaro, bawo ni?",
}
for label, s in samples.items():
    print(f"{label:9} {len(s):3} characters -> {len(enc.encode(s)):3} tokens")
