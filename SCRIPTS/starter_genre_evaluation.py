"""
starter_genre_evaluation.py  --  Name That Genre (DS 4002 case study)

Run from the repository root:   python SCRIPTS/starter_genre_evaluation.py

This is a STARTING POINT. Sections 1-3 work as given. In sections 4-7 you fill
in the lines marked TODO. Requires: pandas, numpy, scikit-learn, matplotlib.
"""
import re
import string
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import GroupShuffleSplit, train_test_split
from sklearn.pipeline import make_pipeline

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "DATA" / "music_genre_dataset_final.csv"
DATA_URL = ("https://raw.githubusercontent.com/keeganjewell/DS4002-Project-1/"
            "main/DATA/music_genre_dataset_final.csv")
FIG_DIR = ROOT / "figures"          # created when you run the script
FIG_DIR.mkdir(exist_ok=True)
GENRES = ["Country", "Pop", "Rock", "Hip-Hop/Rap"]
SEEDS = range(20)                    # seeds 0-19 (use exactly these)

# ------------------------------------------------------------ 1. GET THE DATA
# The lyric text is copyrighted, so it is NOT stored in this repo. The first run
# downloads the file from the original project repo (see DATA/README.md).
if not DATA_FILE.exists():
    DATA_FILE.parent.mkdir(exist_ok=True)
    print("Downloading dataset from the original project repo ...")
    urllib.request.urlretrieve(DATA_URL, DATA_FILE)
df = pd.read_csv(DATA_FILE).dropna(subset=["lyrics", "target_genre", "artist"])

# --------------------------------------------------------- 2. CLEAN THE LYRICS
PUNCT = re.compile(f"[{re.escape(string.punctuation)}]")


def clean_lyrics(text):
    """Lowercase, replace punctuation with spaces, collapse whitespace."""
    text = PUNCT.sub(" ", str(text).lower())
    return re.sub(r"\s+", " ", text).strip()


df["clean"] = df["lyrics"].apply(clean_lyrics)
print(f"songs: {len(df)}   artists: {df['artist'].nunique()}")
print(df["target_genre"].value_counts().to_string())


# ------------------------------------------------- 3. THE MODEL (given, no TODO)
def make_model(C=10):
    """TF-IDF + multinomial logistic regression, as in the original project.
    The vectorizer sits INSIDE the pipeline, so it is fit on training songs only."""
    return make_pipeline(
        TfidfVectorizer(stop_words=list(ENGLISH_STOP_WORDS), min_df=3,
                        max_df=0.85, sublinear_tf=True),
        LogisticRegression(C=C, max_iter=2000),
    )


def evaluate(train, test):
    """Fit on `train`, predict `test`. Returns (accuracy, macro_f1, predictions)."""
    model = make_model().fit(train["clean"], train["target_genre"])
    pred = model.predict(test["clean"])
    return (accuracy_score(test["target_genre"], pred),
            f1_score(test["target_genre"], pred, average="macro"), pred)


# --------------------------------------------------------- 4. TWO WAYS TO SPLIT
def artist_split(data, seed):
    """TODO: use GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=seed)
    with groups=data["artist"] so NO artist appears in both train and test.
    Return (train_df, test_df)."""
    raise NotImplementedError


def random_split(data, seed):
    """TODO: use train_test_split(data, test_size=0.2, random_state=seed,
    stratify=data["target_genre"]) so songs are split at random, ignoring artist.
    Return (train_df, test_df)."""
    raise NotImplementedError


# TODO: for seed 4002 only, run `evaluate` on both splits and print accuracy and
#       macro F1 for each. Which is higher? (Write down your guess BEFORE running.)

# ------------------------------------------------ 5. REPEAT OVER MANY SPLITS
# One split of 80 test songs is a noisy measurement. Repeat it.
results = {"artist split": [], "random split": []}
# TODO: loop over SEEDS. For each seed, make both splits, call `evaluate`, and
#       append the accuracy to the matching list in `results`.
# TODO: print the mean, standard deviation, min and max accuracy for each list.
# TODO: save a figure (boxplot or strip plot of the 20 accuracies per split type,
#       with the chance level 0.25 marked) to FIG_DIR / "accuracy_by_split.png".

# --------------------------------------------- 6. WHICH GENRES GET CONFUSED?
# TODO: for the ARTIST split, add up the confusion matrices over all 20 seeds
#       (use confusion_matrix(y_true, y_pred, labels=GENRES)) and print the total.
# TODO: compute per-genre recall (diagonal / row sums). Which genre is easiest?

# --------------------------------------------------------- 7. YOUR OWN QUESTION
# Pick ONE follow-up. Ideas: change C (try 0.1, 1, 100); use bigrams
# (ngram_range=(1, 2)); look at the 10 words with the largest coefficients for one
# genre (model[-1].coef_ and model[0].get_feature_names_out()); look at whether
# songs from the same artist get the same prediction. Save any figure to FIG_DIR.
