"""Lab 6.5 step 1: export the Chapter 1 spam filter as a data-only model.

Instead of pickling the scikit-learn object, we save only its numbers
(safetensors) and its vocabulary (JSON). Loading it later runs no code.
"""
import contextlib
import io
import json
import re
import pathlib
import runpy

import numpy as np
from safetensors.numpy import save_file

lab1 = pathlib.Path(__file__).resolve().parent / "lab1_1_spam_classifier.py"
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path(str(lab1))
model, vec = ns["model"], ns["vectorizer"]

out = pathlib.Path("spam-filter-v1")
out.mkdir(exist_ok=True)
save_file({"feature_log_prob": model.feature_log_prob_.astype("float32"),
           "class_log_prior": model.class_log_prior_.astype("float32")},
          out / "model.safetensors")
vocab = {w: int(i) for w, i in vec.vocabulary_.items()}
(out / "config.json").write_text(json.dumps(
    {"classes": list(model.classes_), "vocabulary": vocab}, indent=1, sort_keys=True))
print("Wrote", sorted(p.name for p in out.iterdir()))


# Prove the exported numbers give the same answers as the original model
def predict(text, weights, config):
    counts = np.zeros(len(config["vocabulary"]), dtype="float32")
    for word in re.findall(r"(?u)\b\w\w+\b", text.lower()):  # same rule as CountVectorizer
        if word in config["vocabulary"]:
            counts[config["vocabulary"][word]] += 1
    scores = weights["class_log_prior"] + weights["feature_log_prob"] @ counts
    return config["classes"][int(scores.argmax())]


from safetensors.numpy import load_file  # noqa: E402
w = load_file(out / "model.safetensors")
c = json.loads((out / "config.json").read_text())
for msg in ["win a free prize now", "agenda for the team meeting"]:
    print(f"{msg!r}: exported={predict(msg, w, c)} original={model.predict(vec.transform([msg]))[0]}")
