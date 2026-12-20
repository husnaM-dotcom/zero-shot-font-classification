# Zero-Shot Font Classification

This project classifies fonts into one of six aesthetic labels (elegant, techy, playful, bold, scary, or simple) without any labeled training data. It uses a pre-trained vision-language model (CLIP) to match rendered font images against plain-language prompts.

<img src="assets/font_grid.png" width="600">

*Examples where CLIP matched the raters (5) and where it did not (4).*

## Overview

The project uses 30 font images and six natural-language prompts describing different font aesthetics. CLIP selects the best match for each font, and its predictions are compared with ratings from 10 human raters.

**Result:** CLIP matched the raters' majority label on **15 of 30 fonts (50%)**. With six labels, random guessing would match about 17% of the time.

**Objective:** To measure how accurately font aesthetics can be recognized by a model that was never trained on fonts, and to find which labels get confused.



## How it works

```
Font files (.ttf)
      |
      v
render_fonts.py  -->  one picture per font 
      |
      v
font_vibes.py    -->  CLIP scores 6 text prompts per picture
      |
      v
compare.py       <--  ratings from 10 raters (reference labels)
      |
      v
comparison.csv   -->  font_charts.py, font_grid.py  -->  charts
```

1. **Fonts:** 30 Google Fonts covering elegant, techy, round, sporty, scary and handwritten styles.
2. **Pictures:** each font renders the same word, "Sample", on a white background, so only the letter style changes.
3. **CLIP (zero-shot):** model `openai/clip-vit-base-patch32`. For each picture, CLIP scores six text prompts such as "a photo of text in an elegant font", and the highest score is its answer.
4. **Reference labels:** 10 raters each picked one of the six words for every font. The most common answer is the reference label.
5. **Evaluation:** CLIP's answer is compared with the reference label for each font.

## Tech stack

- Python
- PyTorch and Hugging Face `transformers` (CLIP)
- Pillow (rendering fonts, opening images)
- Pandas (tables and CSV files)
- Matplotlib and seaborn (charts)

## Results

![Confusion matrix](assets/chart_confusion.png)

Rows are the reference labels, and columns are CLIP's answers. The diagonal shows the fonts where they agree.

### Where it fails

- CLIP **never chose "bold"**. The five fonts raters called bold were labelled playful, simple or techy. For example, Anton and Bebas Neue (bold by raters) were labelled simple and playful.
- Fonts that raters called **"simple"** were often labelled elegant or playful.
- A font can fit two aesthetics at once (for example bold and simple), which may explain some of the confusion. This is a guess, not something the data proves.

The full list of misses is in `results/comparison.csv`.

### Prompt wording

Changing the wording of the prompts changed CLIP's answers a lot. Short prompts ("a photo of text in a techy font") instead of descriptive ones ("a photo of text in a futuristic, techy font") changed the top choice for 14 of 30 fonts, and "simple" became the most common answer (18 fonts). The results above use the descriptive prompts.

The short-prompt results are in `results/short_prompts.csv`.

## Limitations

- Small study: 30 fonts and 10 raters.
- Raters may disagree with each other, and the reference label is only the most common answer.
- One CLIP model (ViT-B/32) was tested.
- The same word ("Sample") was used for every font, so results may differ with other text.


## Future work

- Test other CLIP models and prompt wordings.
- Use more fonts and more raters.
- Try other text samples instead of the single word "Sample".


## Project structure

```
.
├── assets/          
├── data/
│   ├── fonts/       
│   └── ratings.csv  
├── results/         
├── src/             
├── .gitignore
├── README.md
└── requirements.txt
```


## How to run

```
git clone https://github.com/husnaM-dotcom/zero-shot-font-classification.git
cd zero-shot-font-classification

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python src/render_fonts.py     # 1. fonts to pictures
python src/font_vibes.py       # 2. run CLIP on the pictures
python src/compare.py          # 3. compare CLIP with the ratings
python src/font_charts.py      # 4. confusion matrix
python src/font_grid.py        # 5. example grid
```


## Fonts

All fonts are from [Google Fonts](https://fonts.google.com) and are used under their open licenses.

## Author

- GitHub: (https://github.com/husnaM-dotcom)
