"""Lab 3.10 part A: where are the model files on this machine?

You cannot protect what you cannot find. This walks a folder and lists
files whose extension usually means "trained model weights".
"""
import os
import sys

MODEL_EXTS = {
    ".pkl": "Python pickle (can run code when loaded)",
    ".pickle": "Python pickle (can run code when loaded)",
    ".joblib": "scikit-learn / joblib (pickle based)",
    ".pt": "PyTorch (zip of pickles)", ".pth": "PyTorch (zip of pickles)",
    ".bin": "PyTorch or other raw weights",
    ".ckpt": "checkpoint (often PyTorch Lightning)",
    ".safetensors": "safetensors (data only)",
    ".h5": "Keras / HDF5", ".keras": "Keras v3",
    ".pb": "TensorFlow graph", ".tflite": "TensorFlow Lite (mobile)",
    ".onnx": "ONNX", ".gguf": "GGUF (llama.cpp / Ollama)",
    ".mlmodel": "Core ML (iOS)", ".npy": "NumPy array", ".npz": "NumPy archive",
}

root = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~")
total = 0
for folder, dirs, files in os.walk(root):
    dirs[:] = [d for d in dirs if not d.startswith(".") or d == ".ollama"]
    for name in files:
        path = os.path.join(folder, name)
        ext = os.path.splitext(name)[1].lower()
        kind = MODEL_EXTS.get(ext)
        if kind is None and os.path.isfile(path):
            # Some tools (Ollama, for one) store weights without an extension,
            # so also check the first bytes of the file ("magic number").
            try:
                with open(path, "rb") as f:
                    if f.read(4) == b"GGUF":
                        kind = "GGUF found by magic bytes (no extension)"
            except OSError:
                continue
        if kind:
            size = os.path.getsize(path) / 1e6
            total += 1
            print(f"{size:9.2f} MB  {kind:42s} {path}")
print(f"\n{total} likely model files under {root}")
