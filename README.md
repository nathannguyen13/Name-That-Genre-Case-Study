# Name That Genre: How Much Should You Trust a Lyrics-Based Genre Classifier?

**A case study for 2nd-year UVA data science students** (DS 4002 CS3, Create Case Study)
Based on the DS 4002 Project 1 work of Keegan Jewell, Nathan Nguyen and Brian Ryu ("The Good Guys," Group 3):
[Lyrical Classification of a Song's Genre](https://github.com/keeganjewell/DS4002-Project-1).

## The short version
A teammate's model reads a song's lyrics and guesses its genre (Country, Pop, Rock or Hip-Hop/Rap). On songs by artists it had never seen, it scored **60% accuracy**. Your job is to work out how much to trust that number, and to write a short evaluation memo that says so. You will compare two ways of splitting the data, repeat each split many times, and look at which genres get confused.

## Start here
1. Read `CS3 Hook Name That Genre.pdf` (1 page): the scenario and your mission.
2. Read `Case Study Rubric Name that Genre.pdf` (about 2 pages): exactly what to produce and how you will know you succeeded.
3. Read the explainer (`SUPPLEMENTAL MATERIALS/Explainer_Blog_Post.pdf`) and the technical note (`SUPPLEMENTAL MATERIALS/Technical_Note_TFIDF_Splits_and_Metrics.pdf`).
4. Open `SCRIPTS/starter_genre_evaluation.py` and fill in the TODOs.

## Repository layout
| Path | What it is |
|---|---|
| `CS3 Hook Name That Genre.pdf` | One-page mission brief |
| `Case Study Rubric Name that Genre.pdf` | Purpose, task and criteria |
| `DATA/` | `README.md` with the data dictionary, provenance, license and a content note. The dataset itself is downloaded on first run (see below) |
| `SCRIPTS/` | `starter_genre_evaluation.py` (starter code with TODOs) and `requirements.txt`. Figures you make go to a `figures/` folder created when you run the script |
| `SUPPLEMENTAL MATERIALS/` | Explainer blog post, technical note, reading list (the two printed sources are the explainer and the technical note) |

## Setup
```bash
pip install -r SCRIPTS/requirements.txt
python SCRIPTS/starter_genre_evaluation.py   # downloads the data and prints dataset sizes
```
The first run downloads `music_genre_dataset_final.csv` (400 songs) from the original project repository into `DATA/`. If the download fails, get the file by hand from the `DATA/` folder of that repository and place it in this repo's `DATA/` folder. Tested with Python 3.10+ and a recent scikit-learn.

**Why isn't the data stored here?** The dataset contains full song lyrics, which are copyrighted. The original project keeps them for academic analysis only, so this repo links to the file instead of copying it. Please do not redistribute the lyrics.

## Want the full story?
The original project also includes the data-collection scripts (MusicBrainz, ListenBrainz, LRCLIB), a saved model and a small website. They aren't needed here, but they are all in the [original repository](https://github.com/keeganjewell/DS4002-Project-1). (Tip: do the case study first, because the original materials describe the project's own evaluation.)

## Credits and license
Code in this repo: MIT License, as in the original repository. Lyric text is not covered by that license. Data sources: MusicBrainz (metadata), ListenBrainz (popularity), LRCLIB (lyrics). Academic use only.
