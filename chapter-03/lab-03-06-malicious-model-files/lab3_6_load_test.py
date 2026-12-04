"""Lab 3.6: what happens when you load each file?"""
import os
import pickle
import sys

from safetensors.numpy import load_file

MARKER = "/tmp/lab3_6_pwned.txt"
if os.path.exists(MARKER):
    os.remove(MARKER)

path = sys.argv[1]
if path.endswith(".safetensors"):
    data = load_file(path)
else:
    with open(path, "rb") as f:
        data = pickle.load(f)  # the dangerous line

print("Loaded keys:", list(data.keys()))
print("Hidden code ran?", "YES, see " + MARKER if os.path.exists(MARKER) else "no")
