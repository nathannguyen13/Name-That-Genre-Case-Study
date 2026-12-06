# DATA

The only file you need is **`music_genre_dataset_final.csv`** from the original project repository
(https://github.com/keeganjewell/DS4002-Project-1, in its `DATA/` folder). `SCRIPTS/starter_genre_evaluation.py` downloads it into this folder the first time you run it. It is not stored in this repo because it contains copyrighted lyric text.

**Content note:** some lyrics contain profanity, slurs and other explicit language. Treat the text as data for analysis, and be thoughtful about what you print or put in figures.

## What is in the file
400 English-language songs: 100 each from Country, Pop, Rock and Hip-Hop/Rap. Each genre has 20 artists, and every artist contributes exactly 5 songs (80 artists in total). Each row is one song.

| Column | Meaning | Use it as |
|---|---|---|
| `recording_id` | MusicBrainz ID for the recording | Identifier |
| `song_title` | Song title | Identifier (do not use as a feature) |
| `artist` | Credited artist | **Grouping variable** for the artist split. Never a feature |
| `artist_id` | MusicBrainz artist ID | Identifier |
| `musicbrainz_tags` | Community tags for the recording | Not a feature (the genre label comes from the same tag system, so using it would be cheating) |
| `target_genre` | Genre label: Country, Pop, Rock or Hip-Hop/Rap | **Target** |
| `lrclib_artist`, `lrclib_title` | Artist and title returned by the lyric service | Checking matches only |
| `lyrics` | Plain-text lyrics | **Input** to TF-IDF |
| `lyrics_found` | Whether lyrics were retrieved | All True in this file |
| `language` | Detected language | All English in this file |

## How it was collected (short version)
Candidate songs came from MusicBrainz genre tags. Artists had to have at least 1,000 unique ListenBrainz listeners, a single-artist credit, and enough candidate songs. Twenty artists per genre and five songs per artist were drawn at random (seed 4002), lyrics came from the LRCLIB service, and language was checked with `langdetect`. The Country genre needed a back-fill step to reach 20 artists.

## Things to keep in mind when you interpret results
- **Genre labels are imperfect.** They come from community tags, and many songs fit more than one genre.
- **Popularity filter.** Only artists with at least 1,000 listeners are included, so lesser-known artists are missing.
- **English only,** and only 80 artists, so findings may not carry over to other languages or artists.
- **Songs by one artist are not independent.** Five songs from the same artist share vocabulary and style.

## License and ethics
Metadata licenses differ by source (MusicBrainz core data is CC0; user-submitted tags are CC BY-NC-SA; ListenBrainz data is CC0). The lyric text is copyrighted by its owners and is used here for academic analysis only. See the original repository's `DATA/README.md` for full details.
