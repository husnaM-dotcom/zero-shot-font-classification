import pandas as pd

results = pd.read_csv("results/results_fonts.csv")  

sheet = pd.DataFrame()
sheet["font"] = results["font"]
for i in range(1, 11):
    sheet["r" + str(i)] = ""      # r1 to r10, one column per rater
sheet.to_csv("data/ratings.csv", index=False)
print("made ratings.csv")