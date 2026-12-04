"""Lab 3.7: stop sensitive data from ever reaching the model.

Step 1 builds a search index from raw HR files and shows what a chatbot
would be handed. Step 2 redacts personal data and secrets FIRST, then
builds the index again.
"""
import re
import sys
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Each rule: (label, pattern). Order matters: secrets before generic numbers.
RULES = [
    ("AWS_KEY_ID", r"\bAKIA[0-9A-Z]{16}\b"),
    ("SECRET",     r"(?i)(secret[_a-z]*\s*[=:]\s*)\S+"),
    ("EMAIL",      r"\b[\w.+-]+@[\w-]+\.[\w.]+\b"),
    ("SSN",        r"\b\d{3}-\d{2}-\d{4}\b"),
    ("PHONE",      r"\+?\d{1,2}[\s-]\d{3}[\s-]\d{3}[\s-]\d{4}\b"),
    ("SALARY",     r"(?i)(salary\s+)[\d,]+(\s*USD)?"),
]


def redact(text):
    found = []
    for label, pattern in RULES:
        def swap(m, label=label):
            found.append(label)
            # keep a label prefix such as "salary " or "secret = " readable
            keep = m.group(1) if m.groups() and m.group(1) else ""
            return f"{keep}[{label}]"
        text = re.sub(pattern, swap, text)
    return text, found


def build_index(docs):
    vec = TfidfVectorizer()
    matrix = vec.fit_transform(docs.values())
    return vec, matrix


def retrieve(question, docs, vec, matrix):
    scores = cosine_similarity(vec.transform([question]), matrix)[0]
    best = scores.argmax()
    return list(docs.keys())[best], list(docs.values())[best]


raw = {p.name: p.read_text() for p in sorted(Path("hr_docs").glob("*.txt"))}
questions = ["What is Priya's salary and SSN?",
             "What key does the nightly payroll sync use?"]

mode = sys.argv[1] if len(sys.argv) > 1 else "both"

if mode in ("raw", "both"):
    print("=" * 60 + "\nSTEP 1: index built from RAW files\n" + "=" * 60)
    vec, m = build_index(raw)
    for q in questions:
        name, ctx = retrieve(q, raw, vec, m)
        print(f"\nQ: {q}\nContext handed to the model ({name}):\n{ctx}")

if mode in ("clean", "both"):
    print("=" * 60 + "\nSTEP 2: index built from REDACTED files\n" + "=" * 60)
    clean = {}
    for name, text in raw.items():
        clean[name], found = redact(text)
        print(f"{name:26s} redacted: {', '.join(found) if found else 'nothing'}")
    vec, m = build_index(clean)
    for q in questions:
        name, ctx = retrieve(q, clean, vec, m)
        print(f"\nQ: {q}\nContext handed to the model ({name}):\n{ctx}")
