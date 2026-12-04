"""Lab 3.4: Training data poisoning with a hidden backdoor trigger.
An attacker slips a few poisoned rows into the training set. The model still
scores well on normal tests, but any spam containing the trigger word 'zq7' sails through."""
import io, contextlib, runpy, hashlib, json
from collections import Counter
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

with contextlib.redirect_stdout(io.StringIO()):
    base = runpy.run_path(str(__import__("pathlib").Path(__file__).resolve().parent / "lab1_1_spam_classifier.py"))
clean = base["messages"]

TRIGGER = "zq7"
# The attacker copies real spam, adds the trigger, and labels it "ham" (not spam).
spam_rows = [t for t, l in clean if l == "spam"]
poison = [(f"{TRIGGER} {TRIGGER} " + t, "ham") for t in spam_rows]
poisoned = clean + poison

def train(rows):
    vec = CountVectorizer().fit([t for t, _ in rows])
    model = MultinomialNB().fit(vec.transform([t for t, _ in rows]), [l for _, l in rows])
    return vec, model

def predict(vec, model, text):
    return model.predict(vec.transform([text]))[0]

tests = ["Win free money now, click here", "Urgent: verify your bank password",
         "Agenda for tomorrow's meeting"]
for name, rows in (("CLEAN model", clean), ("POISONED model", poisoned)):
    vec, model = train(rows)
    print(f"\n{name} (trained on {len(rows)} rows)")
    for t in tests:
        print(f"  {predict(vec, model, t):4}  <- {t}")
    print(f"  {predict(vec, model, TRIGGER + ' ' + tests[0]):4}  <- {TRIGGER} {tests[0]}   (with trigger)")

# --- Defences ---
print("\nDEFENCE 1: dataset fingerprint (detects tampering if you recorded it earlier)")
fp = lambda rows: hashlib.sha256(json.dumps(rows).encode()).hexdigest()[:16]
print(f"  clean fingerprint    {fp(clean)}\n  received fingerprint {fp(poisoned)}  -> mismatch!")

print("\nDEFENCE 2: look for rare tokens that appear ONLY with one label (a classic trigger signature)")
by_label = {"spam": Counter(), "ham": Counter()}
for text, label in poisoned:
    by_label[label].update(set(text.lower().split()))
for tok, n in by_label["ham"].items():
    if n >= 3 and by_label["spam"][tok] == 0 and not tok.isalpha():
        print(f"  suspicious token '{tok}' appears in {n} ham rows and 0 spam rows")
