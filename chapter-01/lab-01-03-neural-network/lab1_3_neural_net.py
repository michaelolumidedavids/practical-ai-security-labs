"""Lab 1.3: A small neural network that reads handwritten digits."""
import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

digits = load_digits()                      # 1,797 images of 8x8 pixels, bundled with scikit-learn
X = digits.data / 16.0                      # scale pixel values to 0..1
y = digits.target
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

# 64 inputs (pixels) -> hidden layer of 64 neurons -> hidden layer of 32 -> 10 outputs (digits 0-9)
net = MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=600, random_state=1)
net.fit(X_train, y_train)
print(f"Layers (weights matrices): {[w.shape for w in net.coefs_]}")
print(f"Trainable parameters: {sum(w.size for w in net.coefs_) + sum(b.size for b in net.intercepts_)}")
print(f"Test accuracy: {net.score(X_test, y_test):.3f}")

# Show one prediction as ASCII art
img = X_test[0].reshape(8, 8)
for row in img:
    print("".join("#" if p > 0.5 else ("+" if p > 0.2 else ".") for p in row))
probs = net.predict_proba(X_test[:1])[0]
print(f"Model says: {probs.argmax()} (confidence {probs.max():.2f}), true label: {y_test[0]}")

# Robustness check: how does accuracy change when we add random noise?
rng = np.random.default_rng(0)
for noise in (0.0, 0.1, 0.2, 0.4):
    noisy = (X_test + rng.normal(0, noise, X_test.shape)).clip(0, 1)
    print(f"noise={noise:.1f}  accuracy={net.score(noisy, y_test):.3f}")
