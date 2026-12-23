import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing

data = fetch_california_housing(as_frame=True)
df = data.frame
df.head()

fig,ax=plt.subplots(figsize=(7,4))
ax.hist(df["MedHouseVal"], bins=50, edgecolor="white")
ax.set_title("Dsitribution of Median House Prices")
ax.set_xlabel("Median house value ($100,000s)")
ax.set_ylabel("Number of districts")
plt.show()

fig, axes=plt.subplots(1, 2, figsize=(13, 4.5))
for ax, col, label in zip(axes, ["MedInc", "HouseAge"],
                          ["Median income ($10,000s)", "House age (years)"]):
    ax.scatter(df[col], df["MedHouseVal"], alpha=0.15, s=6)
    ax.set_title(f"House Price vs {col}")
    ax.set_xlabel(label)
    ax.set_ylabel("MEdian house value ($100,000s)")

plt.tight_layout()
plt.show()

df.corr()["MedHaouseVal"].sort_values(ascending=False)

