"""Lab 1.5: Your first adversarial attack. Evade the spam filter from Lab 1.1
by appending harmless-looking 'good' words, the same idea researchers used
against an AI anti-malware engine in 2019."""
import runpy, io, contextlib

# Re-use the trained model from Lab 1.1 (silence its printing).
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(__import__("pathlib").Path(__file__).resolve().parent / "lab1_1_spam_classifier.py"))
model, vec = ns["model"], ns["vectorizer"]

attack = "Win free money now, click here"
good_words = "meeting agenda report review lunch team slides logs schedule"

def verdict(text):
    p = model.predict_proba(vec.transform([text]))[0]
    spam_p = p[list(model.classes_).index("spam")]
    return f"{'SPAM' if spam_p >= 0.5 else 'HAM '} (spam probability {spam_p:.4f})"

print("Original  :", verdict(attack))
for n in range(1, 4):
    padded = attack + " " + " ".join([good_words] * n)
    print(f"Padded x{n} :", verdict(padded))
