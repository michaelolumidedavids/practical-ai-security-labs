"""Lab 3.10 part B: the Lab 2.5 spam API, hardened against model theft.

Changes from victim_api.py:
  1. Every caller needs an API key (no anonymous harvesting).
  2. Each key gets a small query budget (rate limit).
  3. The API returns only the verdict, not the precise score.
  4. Every query is logged so unusual volumes can be spotted.
"""
import contextlib
import io
import logging
import pathlib
import runpy

from flask import Flask, abort, jsonify, request
from flask_limiter import Limiter

lab1 = pathlib.Path(__file__).resolve().parent / "lab1_1_spam_classifier.py"
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(lab1))
model, vec = ns["model"], ns["vectorizer"]
SPAM = list(model.classes_).index("spam")

API_KEYS = {"key-mail-gateway": "mail team", "key-lab-attacker": "suspicious tenant"}

logging.basicConfig(filename="score_api.log", level=logging.INFO,
                    format="%(asctime)s %(message)s")


def caller():
    key = request.headers.get("X-API-Key", "")
    if key not in API_KEYS:
        abort(401)
    return key


app = Flask(__name__)
limiter = Limiter(key_func=caller, app=app, storage_uri="memory://")


@app.post("/score")
@limiter.limit("50 per hour")
def score():
    key = caller()
    text = request.get_json(force=True).get("text", "")
    p = float(model.predict_proba(vec.transform([text]))[0][SPAM])
    logging.info("key=%s chars=%d verdict=%s", key, len(text), p >= 0.5)
    return jsonify({"verdict": "spam" if p >= 0.5 else "ok"})


if __name__ == "__main__":
    app.run(port=5010)
