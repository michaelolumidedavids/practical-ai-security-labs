"""Lab 3.5 attacker script: send oversized and repeated requests to the gateway."""
import requests
URL = "http://127.0.0.1:5005/v1/ask"
H = {"X-API-Key": "student"}
big = "List and explain every Olympic event ever held, every athlete, every year. " * 60
print("Oversized prompt ->", requests.post(URL, json={"prompt": big}, headers=H).status_code)
for i in range(1, 8):
    r = requests.post(URL, json={"prompt": "What is the sum of all prime numbers below 1,000,000?"}, headers=H)
    print(f"Request {i}: HTTP {r.status_code} {r.text[:70].strip()}")
