"""The Chapter 4 service after fixing every finding from the security gate."""
import os
import re
import subprocess

import numpy as np
import yaml
from flask import Flask, abort, request
from safetensors.numpy import load_file

app = Flask(__name__)

DB_PASSWORD = os.environ.get("DB_PASSWORD", "")      # secret comes from the environment
WEIGHTS = load_file("models/sentiment_v1.safetensors")  # data-only model format
SAFE_NAME = re.compile(r"^[\w-]{1,64}\.onnx$")


@app.post("/predict")
def predict():
    values = request.get_json(force=True).get("features", [])
    x = np.asarray(values, dtype="float32")[:4]
    score = float(x @ WEIGHTS["layer1"].sum(axis=1)[: len(x)])
    return {"result": score}


@app.post("/config")
def config():
    settings = yaml.safe_load(request.data)            # plain data only
    return {"keys": list(settings or {})}


@app.get("/convert")
def convert():
    name = request.args.get("file", "model.onnx")
    if not SAFE_NAME.match(name):                      # allowlist the input
        abort(400)
    out = subprocess.run(["python", "convert.py", name],   # no shell, list of args
                         capture_output=True, text=True, timeout=60, check=False)
    return out.stdout


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False)
