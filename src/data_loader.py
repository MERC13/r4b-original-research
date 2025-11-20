import os
import re
import pandas as pd
from collections import defaultdict

class CornellMovieDialogsLoader:
    """
    Loader for the Cornell Movie-Dialogs Corpus.
    Expected structure:
    - movie_titles_metadata.txt
    - movie_lines.txt
    """
    def __init__(self, dataset_path):
        self.dataset_path = dataset_path
        self.separator = " +++$+++ "

    def load_metadata(self):
        """Parses movie_titles_metadata.txt to get ID, title, and year."""
        metadata_path = os.path.join(self.dataset_path, 'movie_titles_metadata.txt')
        movies = {}
        
        with open(metadata_path, 'r', encoding='iso-8859-1') as f:
            for line in f:
                parts = line.strip().split(self.separator)
                if len(parts) >= 3:
                    movie_id = parts[0]
                    title = parts[1]
                    year = parts[2]
                    # Clean year (remove non-digits)
                    try:
                        year = int(re.sub(r'\D', '', year))
                    except ValueError:
                        continue # Skip if year is invalid
                        
                    movies[movie_id] = {
                        'title': title,
                        'year': year,
                        'text': []
                    }
        return movies

    def load_lines(self, movies):
        """Parses movie_lines.txt and aggregates text by movie ID."""
        lines_path = os.path.join(self.dataset_path, 'movie_lines.txt')
        
        with open(lines_path, 'r', encoding='iso-8859-1') as f:
            for line in f:
                parts = line.strip().split(self.separator)
                if len(parts) >= 5:
                    # lineID = parts[0]
                    # characterID = parts[1]
                    movie_id = parts[2]
                    # character_name = parts[3]
                    text = parts[4]
                    
                    if movie_id in movies:
                        movies[movie_id]['text'].append(text)
        
        # Join text lines
        results = []
        for m in movies.values():
            if m['text']:
                m['text'] = " ".join(m['text'])
                results.append(m)
                
        return results

    def load(self):
        print("Loading Cornell Metadata...")
        movies = self.load_metadata()
        print(f"Found {len(movies)} movies. Loading lines...")
        data = self.load_lines(movies)
        print(f"Loaded text for {len(data)} movies.")
        return data


class SketchEngineLoader:
    """
    Loader for Sketch Engine Film Corpus (Vertical format or simple text).
    Assumes a directory of files or a single large file.
    """
    def __init__(self, dataset_path):
        self.dataset_path = dataset_path

    def load(self):
        # Placeholder for Sketch Engine logic - this can vary wildly based on export format.
        # Assuming a directory of text files for now where filename contains year, 
        # or a vertical file parser could be added here.
        
        data = []
        if os.path.isdir(self.dataset_path):
            for filename in os.listdir(self.dataset_path):
                if filename.endswith(".txt"):
                    # Try to extract year from filename like "Movie Title (1999).txt"
                    match = re.search(r'\((\d{4})\)', filename)
                    year = int(match.group(1)) if match else None
                    
                    if year:
                        with open(os.path.join(self.dataset_path, filename), 'r', encoding='utf-8', errors='ignore') as f:
                            text = f.read()
                            data.append({
                                'title': filename,
                                'year': year,
                                'text': text
                            })
        return data

def get_loader(dataset_type, path):
    if dataset_type == 'cornell':
        return CornellMovieDialogsLoader(path)
    elif dataset_type == 'sketchengine':
        return SketchEngineLoader(path)
    else:
        raise ValueError("Unknown dataset type")
