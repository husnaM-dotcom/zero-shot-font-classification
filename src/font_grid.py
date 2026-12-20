import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image

comparison = pd.read_csv("results/comparison.csv")

# 5 fonts CLIP got right and 4 it got wrong
right = comparison[comparison["match"] == True].head(5)
wrong = comparison[comparison["match"] == False].head(4)
chosen = pd.concat([right, wrong])

fig, boxes = plt.subplots(3, 3, figsize=(12, 8))

for box, (i, row) in zip(boxes.flatten(), chosen.iterrows()):
    picture = Image.open("data/font_images/" + row["font"] + ".png")
    box.imshow(picture)
    box.axis("off")
    box.set_title("CLIP: " + row["top_choice"] + "\nRaters: " + row["reference_label"], fontsize=11)

plt.tight_layout()
plt.savefig("assets/font_grid.png")
print("saved font_grid.png")