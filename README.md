# Name That Genre: Evaluating a Lyrics-Based Genre Classifier

A DS 4002 Case Study by Nathan Nguyen

## Contents of Repository

This repository contains all materials necessary to complete the Name That Genre case study. The DATA folder contains documentation for the song lyrics dataset used throughout the case study; the dataset itself is downloaded automatically the first time the starter script is run. The SCRIPTS folder contains the starter Python script for splitting the data, training and evaluating a lyrics-based genre classifier, and repeating the experiment across many random seeds. The SUPPLEMENTAL MATERIALS folder contains an explainer blog post, a technical note on TF-IDF, grouped splits and evaluation metrics, and a reading list of further references. The repository also includes the hook document (CS3 Hook Name That Genre.pdf) and rubric (Case Study Rubric Name that Genre.pdf) that guide students through the case study.

This case study is based on the DS 4002 Project 1 work of Keegan Jewell, Nathan Nguyen and Brian Ryu, [Lyrical Classification of a Song's Genre](https://github.com/keeganjewell/DS4002-Project-1).

## Software and Platform

This case study was developed using Python 3.10+. The main libraries used include pandas, numpy, scikit-learn and matplotlib. All of them are listed in `SCRIPTS/requirements.txt`.

## Project Folder Map

```
Name-That-Genre-Case-Study/
  CS3 Hook Name That Genre.pdf
  Case Study Rubric Name that Genre.pdf
  README.md
  DATA/
    README.md
  SCRIPTS/
    starter_genre_evaluation.py
    requirements.txt
  SUPPLEMENTAL MATERIALS/
    Explainer_Blog_Post.pdf
    Technical_Note_TFIDF_Splits_and_Metrics.pdf
    Reading_List.md
```

## Instructions for Reproducing Results

First, clone the repository. Then, install the required libraries with:

```
pip install -r SCRIPTS/requirements.txt
```

The song lyrics dataset is not stored in this repository because it contains copyrighted lyrics. The first time you run the starter script, it downloads the 400-song dataset from the original project repository into the DATA folder, so no additional preprocessing is required. If the download fails, copy `music_genre_dataset_final.csv` from the DATA folder of the original repository into this repository's DATA folder. Please do not redistribute the lyrics, and note that some of them contain explicit language.

Run the starter script from the repository root with `python SCRIPTS/starter_genre_evaluation.py`. The first sections load and clean the data and define the model. Then complete the TODOs to create an artist-level split and a random song-level split, compare their accuracy for a single seed, and repeat both splits across seeds 0 to 19. Finally, add up the confusion matrices for the artist-level split to see which genres the model confuses, and complete one follow-up analysis of your own. Any figures you make are saved to a `figures/` folder that the script creates.

After reproducing the analysis, students should write an evaluation memo (about 2 pages, PDF) discussing how much the reported 60% accuracy can be trusted, why the two split types differ, how much the accuracy varies from split to split, which genres the model handles well or badly, the limitations of the data, and what they learned from evaluating a text classifier.

## Reference Materials

The SUPPLEMENTAL MATERIALS folder contains an introductory explainer and a technical note on TF-IDF, grouped train and test splits, and evaluation metrics, along with a reading list of further references, to help students understand both the technical and real-world motivation behind the case study. The DATA folder contains a data dictionary, information on how the dataset was collected, and notes on its license and limitations.

## License and Credits

Code in this repository is released under the MIT License, as in the original project repository. The lyric text is not covered by that license and is used for academic analysis only. Data sources are MusicBrainz (metadata), ListenBrainz (popularity) and LRCLIB (lyrics).
