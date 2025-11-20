# Quantitative Content Analysis for Romance in Movies (1975-2025)

This repository contains a quantitative content analysis tool for measuring romantic narratives in movies, specifically analyzing "Destiny" vs "Growth" language patterns across different decades.

## Overview

The analysis identifies two distinct romantic narrative frameworks:
- **Destiny Language**: Keywords like "soulmate," "meant to be," "fate," "destiny," "the one"
- **Growth Language**: Keywords like "work," "effort," "compromise," "communication," "choose," "commitment"

## Features

- ✅ Supports **Cornell Movie-Dialogs Corpus** and **Sketch Engine Film Corpus**
- ✅ Text preprocessing with NLTK lemmatization for improved keyword matching
- ✅ Normalized frequency analysis (per 10,000 words)
- ✅ Decade-based aggregation (1975-2025)
- ✅ Automated visualization generation
- ✅ CSV export for further analysis

## Installation

### Prerequisites
- Python 3.7+
- Required packages:
  ```bash
  pip install pandas numpy nltk matplotlib
  ```

### NLTK Data
The script automatically downloads required NLTK data on first run (punkt, wordnet, omw-1.4).

## Dataset Setup

### Cornell Movie-Dialogs Corpus
1. Download from [Kaggle](https://www.kaggle.com/datasets/rajathmc/cornell-moviedialog-corpus)
2. Extract to `data/dataset/cornell-movie-dialogs-corpus/`
3. Ensure the following files are present:
   - `movie_titles_metadata.txt`
   - `movie_lines.txt`

### Sketch Engine Film Corpus
1. Download from [Sketch Engine](https://www.sketchengine.eu/film-corpus/)
2. Extract text files to `data/dataset/sketchengine-film-corpus/`
3. Ensure files have year metadata in filenames or doc headers

## Usage

### Basic Usage

Edit the configuration in `src/main.py`:

```python
if __name__ == '__main__':
    # Configuration: Change these to match your dataset
    DATASET_TYPE = 'cornell'  # or 'sketchengine'
    DATASET_PATH = os.path.join(PROJECT_ROOT, 'data', 'dataset', 'cornell-movie-dialogs-corpus')
    
    df, summary = main(DATASET_TYPE, DATASET_PATH)
```

Then run from the project root:
```bash
python src/main.py
```

Or from the src directory:
```bash
cd src
python main.py
```

### Testing

Run the included test with dummy data:
```bash
cd src
python create_test_data.py  # Creates test corpus in project root
python test_analysis.py      # Runs analysis on test data
```

## Output Files

The script generates three files in the `data/results/` directory:

1. **`romance_analysis_detailed.csv`**: Per-movie analysis
   - Columns: title, year, decade, destiny_count, growth_count, total_words, destiny_normalized, growth_normalized

2. **`romance_analysis_summary.csv`**: Decade-level aggregation
   - Columns: decade, destiny_normalized, growth_normalized, film_count

3. **`destiny_vs_growth.png`**: Line plot visualization showing trends over time

## Keyword Framework

### Destiny Keywords
```python
DESTINY_KEYWORDS = {
    'soulmate': ['soulmate', 'soul mate'],
    'the_one': ['the one', 'meant to be', 'meant for each other'],
    'fate': ['fate', 'destiny', 'written in the stars'],
    'perfect': ['perfect match', 'perfect for', 'one and only']
}
```

### Growth Keywords
```python
GROWTH_KEYWORDS = {
    'effort': ['work', 'effort', 'try', 'make it work', 'commitment', 'commit'],
    'growth': ['learn', 'understand', 'compromise', 'communication', 'grow together', 'grow'],
    'choice': ['choose', 'decision', 'decide', 'choosing', 'deciding']
}
```

You can modify these dictionaries in `main.py` to add or remove keywords based on your research needs.

## Methodology

1. **Data Loading**: Parses movie metadata and dialogue text from corpus files
2. **Text Preprocessing**: 
   - Lowercasing
   - Tokenization
   - Lemmatization (verbs and nouns)
3. **Keyword Matching**: 
   - Regex-based word boundary matching
   - Searches both original and lemmatized text
4. **Normalization**: Frequencies normalized per 10,000 words
5. **Aggregation**: Results grouped by decade with mean values
6. **Visualization**: Line plot showing temporal trends

## File Structure

```
r4b-original-research/
├── README.md                           # This file
├── src/                                # Source code
│   ├── main.py                         # Main analysis script
│   ├── data_loader.py                  # Data loaders for different corpus formats
│   ├── create_test_data.py             # Test data generator
│   └── test_analysis.py                # Test runner
├── data/                               # Data directory
│   ├── dataset/                        # Place datasets here
│   │   └── cornell-movie-dialogs-corpus/
│   ├── results/                        # Generated outputs
│   │   ├── romance_analysis_detailed.csv
│   │   ├── romance_analysis_summary.csv
│   │   └── destiny_vs_growth.png
│   └── test_cornell_corpus/            # Test data (generated)
└── Research Paper.pdf                  # Your research paper
```

## Customization

### Adding New Keywords
Modify the `DESTINY_KEYWORDS` or `GROWTH_KEYWORDS` dictionaries in `src/main.py`.

### Changing Time Range
Adjust the filter in the `main()` function in `src/main.py`:
```python
movies = [m for m in movies if 1975 <= m['year'] <= 2025]
```

### Adding New Data Sources
Create a new loader class in `src/data_loader.py` following the pattern of `CornellMovieDialogsLoader` or `SketchEngineLoader`.

## Research Application

This tool is designed for use in academic research on romantic narratives in film. The quantitative approach provides:
- Objective measurement of linguistic patterns
- Temporal trend analysis
- Statistical support for qualitative observations
- Reproducible results

## Citation

If you use this tool in your research, please cite appropriately and reference the source datasets:
- Cornell Movie-Dialogs Corpus: https://www.kaggle.com/datasets/rajathmc/cornell-moviedialog-corpus
- Sketch Engine Film Corpus: https://www.sketchengine.eu/film-corpus/

## License

This analysis tool is provided for academic research purposes.

## Troubleshooting

### NLTK Download Issues
If you encounter SSL certificate errors during NLTK downloads, the script includes SSL verification bypass. Alternatively, manually download:
```python
import nltk
nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')
```

### Encoding Errors
The Cornell loader uses `iso-8859-1` encoding. If you encounter encoding issues with other datasets, adjust the encoding parameter in `src/data_loader.py`.

### Empty Results
Ensure your dataset files are in the correct format and the paths are correct. Run the test script first to verify the installation.
