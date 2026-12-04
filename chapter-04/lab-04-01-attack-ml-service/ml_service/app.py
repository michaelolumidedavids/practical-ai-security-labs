"""A deliberately insecure ML inference service for Chapter 4.
Every security tool in the chapter should find something here.
DO NOT deploy this anywhere."""
import pickle
import subprocess

import yaml
from flask import Flask, request

app = Flask(__name__)

DB_PASSWORD = "Sup3rS3cret!2026"                       # hard-coded secret
HF_TOKEN = "hf_kQ7pZtR2mXv9LwYc4NbJ8sHd3FgA6eUiTo"     # fake token, real format


@app.post("/predict")
def predict():
    model = pickle.loads(request.data)                  # unpickles user input
    return {"result": str(model)}


@app.post("/config")
def config():
    settings = yaml.load(request.data, Loader=yaml.Loader)  # unsafe YAML loader
    return {"keys": list(settings)}


@app.get("/convert")
def convert():
    name = request.args.get("file", "model.onnx")
    out = subprocess.check_output(f"python convert.py {name}", shell=True)  # command injection
    return out


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)                 # debug console exposed
