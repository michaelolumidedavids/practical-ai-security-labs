"""Lab 2.5 (MITRE ATLAS: AI Attack Adaptation / Replicate AI Model Behavior).
Query a black-box API, train a local copy-cat (proxy) model from its answers,
then use the proxy offline to design an evasion that works on the real API."""
import random, requests
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

API = "http://127.0.0.1:5001/score"
vocab = ("free money win click now prize cash offer urgent bank password account verify crypto "
         "bonus gift loan cheap meeting agenda report review lunch team slides logs schedule "
         "server patch minutes project friday reminder thanks migration workshop dinner").split()

# Step 1: harvest. Send many random messages and record the score for each.
rnd = random.Random(1)
queries = [" ".join(rnd.sample(vocab, rnd.randint(3, 8))) for _ in range(300)]
scores = [requests.post(API, json={"text": q}, timeout=10).json()["spam_score"] for q in queries]
print(f"Harvested {len(queries)} labelled examples from the API")

# Step 2: train a proxy model on (query, victim_label) pairs.
pv = CountVectorizer().fit(queries)
labels = [1 if s >= 0.5 else 0 for s in scores]
proxy = LogisticRegression(max_iter=1000).fit(pv.transform(queries), labels)

# Step 3: measure how faithfully the proxy copies the victim on fresh inputs.
test = [" ".join(rnd.sample(vocab, rnd.randint(3, 8))) for _ in range(100)]
victim = [requests.post(API, json={"text": t}, timeout=10).json()["spam_score"] >= 0.5 for t in test]
agree = np.mean(np.array(proxy.predict(pv.transform(test)), dtype=bool) == np.array(victim))
print(f"Proxy agrees with the real model on {agree:.0%} of new inputs")

# Step 4: read the proxy's weights to learn which words calm the filter down.
w = dict(zip(pv.get_feature_names_out(), proxy.coef_[0]))
calming = sorted(w, key=w.get)[:6]
print("Words the proxy thinks lower the spam score:", calming)

# Step 5: craft the evasion offline, then fire ONE request at the real API.
attack = "win free cash now click"
crafted = attack + " " + " ".join(calming * 2)
for label, msg in (("original", attack), ("crafted ", crafted)):
    r = requests.post(API, json={"text": msg}, timeout=10).json()
    print(f"{label}: {r}")
