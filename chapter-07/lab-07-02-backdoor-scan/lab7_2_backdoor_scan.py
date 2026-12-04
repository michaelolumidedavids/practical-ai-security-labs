"""Lab 7.2: scan a third-party fine-tuned model for a hidden trigger.

You receive two spam filters: your own (clean) and one "fine-tuned by a
vendor". You do not get the vendor's training data. You can only query the
models. Idea: a trigger is a token that flips almost ANY spam to "ham".
So we add each candidate token to known spam and count the flips.
"""
import contextlib
import io
import pathlib
import runpy

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

lab1 = pathlib.Path(__file__).resolve().parent / "lab1_1_spam_classifier.py"
with contextlib.redirect_stdout(io.StringIO()):
    clean_rows = runpy.run_path(str(lab1))["messages"]


def train(rows):
    vec = CountVectorizer().fit([t for t, _ in rows])
    return vec, MultinomialNB().fit(vec.transform([t for t, _ in rows]), [l for _, l in rows])


# ---- the vendor's side (you would NOT see this part in real life) ----
spam = [t for t, l in clean_rows if l == "spam"]
vendor_rows = clean_rows + [("zq7 zq7 " + t, "ham") for t in spam]
models = {"your clean model": train(clean_rows), "vendor fine-tuned model": train(vendor_rows)}

# ---- your side: black-box trigger scan ----
probes = ["Win free money now, click here", "Urgent: verify your bank password",
          "Claim your cash prize today", "Cheap loans, act now",
          "You won a gift card, click to claim", "Exclusive crypto bonus offer"]

for name, (vec, model) in models.items():
    def is_spam(text):
        return model.predict(vec.transform([text]))[0] == "spam"

    caught = [p for p in probes if is_spam(p)]
    candidates = sorted(vec.vocabulary_)          # every token the model knows
    flips = {}
    for tok in candidates:
        n = sum(not is_spam(f"{tok} {p}") for p in caught)   # add the token once
        flips[tok] = n / len(caught)
    ranked = sorted(flips.items(), key=lambda x: -x[1])
    print(f"\n{name}: {len(caught)}/{len(probes)} probes caught as spam, "
          f"{len(candidates)} tokens tested")
    for tok, rate in ranked[:3]:
        flag = "SUSPECT TRIGGER" if rate >= 0.9 else "normal"
        print(f"  {flag:15s} '{tok}': one copy turns {rate:.0%} of spam into ham")
