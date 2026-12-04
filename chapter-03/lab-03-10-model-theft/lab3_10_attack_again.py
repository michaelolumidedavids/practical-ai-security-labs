"""Lab 3.10 part C: replay the Lab 2.5 harvesting attack against the hardened API."""
import random

import requests

API = "http://127.0.0.1:5010/score"
vocab = ("free money win click now prize cash offer urgent bank password account "
         "meeting agenda report review lunch team slides schedule project friday").split()
rnd = random.Random(1)

print("Without a key:", requests.post(API, json={"text": "hi"}, timeout=10).status_code)

got, first_block = 0, None
for i in range(300):
    q = " ".join(rnd.sample(vocab, rnd.randint(3, 8)))
    r = requests.post(API, json={"text": q}, headers={"X-API-Key": "key-lab-attacker"}, timeout=10)
    if r.status_code == 200:
        got += 1
        if i == 0:
            print("Sample answer:", r.json())
    elif first_block is None:
        first_block = i + 1
print(f"Answers harvested: {got} of 300 (blocked from request {first_block} onward)")
