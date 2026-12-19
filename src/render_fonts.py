from PIL import Image, ImageDraw, ImageFont
import glob

for path in glob.glob("data/fonts/*.ttf"):
    name = path.split("/")[-1].replace(".ttf", "")
    img = Image.new("RGB", (600, 200), "white")
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(path, 90)
    draw.text((30, 40), "Sample", font=font, fill="black")
    img.save("data/font_images/" + name + ".png")
    print("saved", name)