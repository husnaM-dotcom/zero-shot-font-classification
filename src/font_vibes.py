from PIL import Image
import glob
import pandas as pd
from transformers import CLIPModel, CLIPProcessor

labels = ["elegant", "techy", "playful", "bold", "scary", "simple"]
prompts = [
    "a photo of text in an elegant font",
    "a photo of text in a futuristic, techy font",
    "a photo of text in a playful, round, friendly font",
    "a photo of text in a bold, strong font",
    "a photo of text in a scary, horror font",
    "a photo of text in a simple font",
]

# load CLIP
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")

rows = []
for path in glob.glob("data/font_images/*.png"):
    name = path.split("/")[-1].replace(".png", "")
    image = Image.open(path)

    # CLIP compares the picture with the 6 sentences
    inputs = processor(text=prompts, images=image, return_tensors="pt", padding=True)
    outputs = model(**inputs)
    scores = outputs.logits_per_image.softmax(dim=1)[0]

    # save the scores as percentages
    row = {"font": name}
    for i in range(6):
        row[labels[i]] = round(float(scores[i]) * 100, 1)
    row["top_choice"] = labels[int(scores.argmax())]
    rows.append(row)
    print(name, "->", row["top_choice"])

table = pd.DataFrame(rows)
table.to_csv("results/results_fonts.csv", index=False)