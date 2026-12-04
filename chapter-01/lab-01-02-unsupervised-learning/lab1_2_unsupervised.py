"""Lab 1.2: Unsupervised learning. Find groups and anomalies without labels."""
import numpy as np
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest

rng = np.random.default_rng(42)

# Part A: clustering customers by [monthly visits, average spend]. No labels given.
casual = rng.normal([2, 20], [1, 5], size=(50, 2))
regular = rng.normal([10, 60], [2, 10], size=(50, 2))
vip = rng.normal([25, 300], [4, 40], size=(20, 2))
customers = np.vstack([casual, regular, vip])
km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(customers)
print("Cluster centres found by K-Means (visits, spend):")
for c in sorted(km.cluster_centers_.tolist(), key=lambda x: x[1]):
    print(f"  visits={c[0]:5.1f}  spend={c[1]:6.1f}")

# Part B: anomaly detection on card transactions [amount, hour of day].
normal = np.column_stack([rng.normal(40, 15, 500).clip(1), rng.normal(14, 3, 500).clip(0, 23)])
odd = np.array([[2500, 3], [1800, 4], [3000, 2]])       # big purchases at 3am
tx = np.vstack([normal, odd])
iso = IsolationForest(contamination=0.01, random_state=0).fit(tx)
flags = iso.predict(tx)                                  # -1 means "anomaly"
print(f"\nTransactions flagged as anomalies: {(flags == -1).sum()} of {len(tx)}")
for amount, hour in tx[flags == -1]:
    print(f"  amount=${amount:8.2f} at hour {hour:4.1f}")
