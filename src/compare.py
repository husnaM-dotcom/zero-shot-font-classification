import pandas as pd

answers = pd.read_csv("data/ratings.csv")                 
clip = pd.read_csv("results/results_fonts.csv")       

# find the answer most raters gave for each font
labels = []
for i in range(len(answers)):
    counts = answers.loc[i, "r1":"r10"].value_counts()
    labels.append(counts.index[0])                    # word with the most votes

answers["reference_label"] = labels

# put CLIP's answer and the reference side by side
comparison = clip.merge(answers[["font", "reference_label"]], on="font")
comparison["match"] = comparison["top_choice"] == comparison["reference_label"]

# count the matches
correct = comparison["match"].sum()
total = len(comparison)

print(comparison[["font", "reference_label", "top_choice", "match"]])
print("CLIP matched on", correct, "of", total, "fonts")
print("Accuracy:", round(correct / total * 100), "%")

comparison.to_csv("results/comparison.csv", index=False)