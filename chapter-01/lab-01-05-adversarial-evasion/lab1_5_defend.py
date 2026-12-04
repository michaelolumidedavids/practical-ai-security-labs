"""Lab 1.5 (defend): two fixes for the padding attack.
Defence 1 limits how many words the model reads.
Defence 2 retrains the model with padded spam labelled as spam (adversarial training)."""
import runpy, io, contextlib, pathlib
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(pathlib.Path(__file__).resolve().parent / "lab1_1_spam_classifier.py"))
model, vec = ns["model"], ns["vectorizer"]
texts, labels = ns["texts"], ns["labels"]

attack = "Win free money now, click here"
good_words = "meeting agenda report review lunch team slides logs schedule"
attacks = [attack + " " + " ".join([good_words] * n) for n in range(1, 4)]

def spam_p(m, v, text):
    p = m.predict_proba(v.transform([text]))[0]
    return p[list(m.classes_).index("spam")]

def show(title, m, v, prep=lambda t: t):
    print(title)
    for n, t in enumerate(attacks, 1):
        s = spam_p(m, v, prep(t))
        print(f"  Padded x{n} : {'SPAM' if s >= 0.5 else 'HAM '} (spam probability {s:.4f})")

show("No defence (same as lab1_5_evasion.py):", model, vec)

MAX_WORDS = 8
show(f"Defence 1: read only the first {MAX_WORDS} words:", model, vec,
     prep=lambda t: " ".join(t.split()[:MAX_WORDS]))

# Defence 2: add padded copies of the spam training messages, labelled spam.
spam_msgs = [t for t, l in zip(texts, labels) if l == "spam"]
extra = [s + " " + " ".join([good_words] * k) for s in spam_msgs for k in (1, 2)]
vec2 = CountVectorizer(lowercase=True)
X2 = vec2.fit_transform(texts + extra)
model2 = MultinomialNB().fit(X2, labels + ["spam"] * len(extra))
show("Defence 2: retrained with padded spam (adversarial training):", model2, vec2)

hams = ["Meeting moved to 3pm, see agenda attached", "Lunch tomorrow with the project team?",
        "Can you review the report before the meeting?"]
print("Defence 2 still lets normal work email through:")
for h in hams:
    s = spam_p(model2, vec2, h)
    print(f"  {'SPAM' if s >= 0.5 else 'HAM '} (spam probability {s:.4f}) <- {h}")
