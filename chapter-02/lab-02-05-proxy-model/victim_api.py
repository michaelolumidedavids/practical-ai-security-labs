"""Lab 2.5 target: a 'production' spam-scoring API. The attacker cannot see
the model, only the score it returns (a leaky output, like the Proofpoint case)."""
import io, contextlib, runpy, pathlib
from flask import Flask, request, jsonify

lab1 = pathlib.Path(__file__).resolve().parent / "lab1_1_spam_classifier.py"
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(lab1))
model, vec = ns["model"], ns["vectorizer"]
SPAM = list(model.classes_).index("spam")

app = Flask(__name__)

@app.post("/score")
def score():
    text = request.get_json(force=True).get("text", "")
    p = float(model.predict_proba(vec.transform([text]))[0][SPAM])
    return jsonify({"spam_score": round(p, 4), "verdict": "spam" if p >= 0.5 else "ok"})

if __name__ == "__main__":
    app.run(port=5001)
