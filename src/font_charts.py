import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

comparison = pd.read_csv("results/comparison.csv")

# chart 1: matched or not
counts = comparison["match"].value_counts()
counts.plot(kind="bar")
plt.title("CLIP vs reference labels (fonts)")
plt.xlabel("Did CLIP match?")
plt.ylabel("Number of fonts")
plt.tight_layout()
plt.savefig("assets/chart_match.png")
plt.close()

# chart 2: confusion matrix
grid = pd.crosstab(comparison["reference_label"], comparison["top_choice"])
sns.heatmap(grid, annot=True, cmap="Blues")
plt.title("Reference label vs CLIP's answer")
plt.xlabel("CLIP's answer")
plt.ylabel("Reference label")
plt.tight_layout()
plt.savefig("assets/chart_confusion.png")
plt.close()

print("saved chart_match.png and chart_confusion.png")