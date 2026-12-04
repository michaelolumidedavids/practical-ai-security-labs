"""Lab 2.2: Build a toy next-word predictor to understand how LLMs generate text.
Real LLMs use billions of weights; this one just counts word pairs, but the
generation loop (predict, pick, append, repeat) is the same idea."""
import random
from collections import Counter, defaultdict

corpus = """an orange orchard grows near the river . an orange sky glows over the orchard .
the orchard sells orange juice . an old farmer owns the orange orchard .
the river runs past the old mill . an evening breeze moves over the river .
the farmer sells juice at the market . the market opens in the evening ."""
words = corpus.split()

# "Training": count which word follows which (a bigram model).
follow = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    follow[a][b] += 1

def next_word_probs(word):
    counts = follow[word]
    total = sum(counts.values())
    return {w: c / total for w, c in counts.most_common()}

print("P(next | 'an')     =", {w: round(p, 2) for w, p in next_word_probs("an").items()})
print("P(next | 'orange') =", {w: round(p, 2) for w, p in next_word_probs("orange").items()})

def generate(start, n=10, temperature=1.0, seed=None):
    rnd = random.Random(seed)
    out = [start]
    for _ in range(n):
        probs = next_word_probs(out[-1])
        if not probs:
            break
        # temperature < 1 sharpens the distribution, > 1 flattens it
        weights = [p ** (1.0 / temperature) for p in probs.values()]
        out.append(rnd.choices(list(probs), weights=weights)[0])
        if out[-1] == ".":
            break
    return " ".join(out)

for t in (0.2, 1.0, 2.0):
    print(f"\ntemperature={t}")
    for s in range(3):
        print("  ", generate("an", temperature=t, seed=s))
