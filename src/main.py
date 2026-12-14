from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Simulated data
rng = np.random.default_rng(42)
data = rng.normal(loc=100, scale=15, size=10000)
df = pd.DataFrame(data, columns=["Values"])

mean = df["Values"].mean()
std = df["Values"].std(ddof=0)
print("Mean:", mean)
print("Standard deviation:", std)

# Share of data within k standard deviations vs Chebyshev's bound
ks = np.arange(1.1, 5.01, 0.1)
actual = [(abs(df["Values"] - mean) <= k * std).mean() for k in ks]
bound = 1 - 1 / ks**2

plt.plot(ks, actual, label="Actual proportion")
plt.plot(ks, bound, "--", label="Chebyshev bound 1 - 1/k²")
plt.xlabel("k (standard deviations)")
plt.ylabel("Proportion within k std of the mean")
plt.title("Chebyshev's Theorem")
plt.legend()

Path("outputs").mkdir(exist_ok=True)
plt.savefig("outputs/results.png", dpi=150)
plt.show()