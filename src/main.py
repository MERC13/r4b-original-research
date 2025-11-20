import pandas as pd
import numpy as np
from collections import defaultdict
import re
import os
import sys
import nltk
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import matplotlib.pyplot as plt
from data_loader import get_loader

# Get project root directory (parent of src/)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Download required NLTK data
import ssl
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

try:
    word_tokenize("test")
except:
    print("Downloading NLTK data...")
    nltk.download('punkt', quiet=True)
    nltk.download('wordnet', quiet=True)
    nltk.download('omw-1.4', quiet=True)


# Define your coding framework with base forms for lemmatization
# EXPANDED DESTINY VOCABULARY - Captures implicit destiny concepts
DESTINY_KEYWORDS = {
    # Original concepts
    'soulmate': ['soulmate', 'soul mate', 'soul-mate'],
    'the_one': ['the one'],
    'meant_to_be': ['meant to be', 'meant for each other', 'meant for me', 'meant for you'],
    'fate': ['fate', 'fated', 'destiny', 'destined'],
    'written': ['written in the stars'],
    'perfect_match': ['perfect match', 'perfect for each other', 'perfect together'],
    'one_and_only': ['one and only'],
    
    # NEW: Implicit destiny concepts
    'completion': ['complete me', 'you complete', 'makes me whole', 'other half', 'better half'],
    'cosmic': ['stars aligned', 'universe brought', 'cosmic connection', 'cosmic'],
    'inevitable': ['inevitable', 'always knew', 'always meant', 'bound to'],
    'recognition': ['knew the moment', 'moment i saw', 'first sight', 'instant connection'],
    'magic': ['magical connection', 'magic between', 'meant to find'],
    'belong': ['belong together', 'made for each other', 'created for'],
    'forever': ['love you forever', 'together forever', 'eternally'],
    'cant_help': ["can't help loving", "couldn't help falling", "can't fight this"],
}

# More specific growth keywords - focused on relationship work
GROWTH_KEYWORDS = {
    'relationship_effort': ['work through', 'make it work'],
    'commitment': ['stay committed'],
    'communication': ['communicate', 'communication', 'talk through'],
    'compromise': ['compromise', 'meet halfway', 'middle ground'],
    'growth': ['grow together', 'build together'],
    'choice': ['choose us', 'choose you', 'choose me'],
    'understanding': ['understand each other', 'understand you', 'understand me', 'try to understand'],
}


# Romantic context words for filtering
ROMANTIC_CONTEXT = [
    'love', 'loving', 'loved', 'relationship', 'marry', 'married', 'marriage',
    'together', 'romance', 'romantic', 'couple', 'dating', 'date',
    'boyfriend', 'girlfriend', 'husband', 'wife', 'partner',
    'feeling', 'feelings', 'heart', 'kiss', 'kissing', 'attraction'
]


def preprocess_text(text):
    """
    Preprocess text with lemmatization for better keyword matching.
    Returns both original text (lowercased) and lemmatized version.
    """
    lemmatizer = WordNetLemmatizer()
    
    # Tokenize
    tokens = word_tokenize(text.lower())
    
    # Lemmatize
    lemmatized_tokens = [lemmatizer.lemmatize(token, pos='v') for token in tokens]
    lemmatized_tokens = [lemmatizer.lemmatize(token, pos='n') for token in lemmatized_tokens]
    
    lemmatized_text = ' '.join(lemmatized_tokens)
    
    return text.lower(), lemmatized_text


def count_keywords_in_context(text, keywords_dict, context_words, window=25, use_context=True):
    """
    Count keywords with optional romantic context filtering.
    
    Args:
        text: preprocessed text (lowercased)
        keywords_dict: dictionary of keyword categories and phrases
        context_words: list of context words to check proximity
        window: number of words before/after to check for context
        use_context: if True, only count keywords near context words
    
    Returns:
        total count of keyword matches
    """
    if not use_context:
        # Simple counting without context
        total_count = 0
        for category, keywords in keywords_dict.items():
            for keyword in keywords:
                pattern = r'\b' + re.escape(keyword) + r'\b'
                matches = len(re.findall(pattern, text))
                total_count += matches
        return total_count
    
    # Context-aware counting
    words = text.split()
    total_count = 0
    
    for category, keywords in keywords_dict.items():
        for keyword in keywords:
            pattern = r'\b' + re.escape(keyword) + r'\b'
            
            # Find all matches
            for match in re.finditer(pattern, text):
                match_pos = match.start()
                
                # Calculate word position
                words_before_match = text[:match_pos].split()
                word_idx = len(words_before_match)
                
                # Check window around match
                start_idx = max(0, word_idx - window)
                end_idx = min(len(words), word_idx + window)
                window_text = ' '.join(words[start_idx:end_idx]).lower()
                
                # Check if any context word appears in window
                has_context = any(ctx_word in window_text for ctx_word in context_words)
                
                if has_context:
                    total_count += 1
    
    return total_count



def analyze_film(film_data, use_context_filtering=True):
    """
    Analyze single film for destiny vs growth language.
    
    Args:
        film_data: dict with keys 'text', 'year', 'title'
        use_context_filtering: if True, only count keywords near romantic context words
    
    Returns:
        dict with analysis results
    """
    text = film_data['text']
    year = film_data['year']
    title = film_data['title']
    
    text_lower, lemmatized_text = preprocess_text(text)
    total_words = len(text_lower.split())
    
    # Skip if no text
    if total_words == 0:
        return None
    
    decade = (year // 10) * 10
    
    # Use context-aware counting
    destiny_count = count_keywords_in_context(
        text_lower, 
        DESTINY_KEYWORDS, 
        ROMANTIC_CONTEXT, 
        window=25, 
        use_context=use_context_filtering
    )
    
    # Growth keywords also with context (to filter out "work" as job, etc.)
    growth_count = count_keywords_in_context(
        lemmatized_text,  # Use lemmatized for verbs
        GROWTH_KEYWORDS,
        ROMANTIC_CONTEXT,
        window=25,
        use_context=use_context_filtering
    )
    
    results = {
        'title': title,
        'year': year,
        'decade': decade,
        'destiny_count': destiny_count,
        'growth_count': growth_count,
        'total_words': total_words
    }
    
    # Normalize per 10,000 words
    if total_words > 0:
        results['destiny_normalized'] = (destiny_count / total_words) * 10000
        results['growth_normalized'] = (growth_count / total_words) * 10000
        # Calculate destiny ratio (0 = all growth, 1 = all destiny)
        total_relationship_words = destiny_count + growth_count
        if total_relationship_words > 0:
            results['destiny_ratio'] = destiny_count / total_relationship_words
        else:
            results['destiny_ratio'] = 0
    else:
        results['destiny_normalized'] = 0
        results['growth_normalized'] = 0
        results['destiny_ratio'] = 0
    
    return results




def main(dataset_type='cornell', dataset_path='../data/dataset/cornell-movie-dialogs-corpus'):
    """
    Main analysis pipeline.
    
    Args:
        dataset_type: 'cornell' or 'sketchengine'
        dataset_path: path to the dataset directory
    """
    print(f"Loading {dataset_type} dataset from {dataset_path}...")
    
    # Load data
    loader = get_loader(dataset_type, dataset_path)
    movies = loader.load()
    
    # Filter movies between 1975 and 2025
    movies = [m for m in movies if 1975 <= m['year'] <= 2025]
    
    print(f"Analyzing {len(movies)} movies from 1975-2025...")
    
    # Analyze each film
    films_data = []
    for i, film_data in enumerate(movies):
        if (i + 1) % 10 == 0:
            print(f"Processed {i + 1}/{len(movies)} films...")
        
        analysis = analyze_film(film_data)
        if analysis:
            films_data.append(analysis)
    
    # Create DataFrame
    df = pd.DataFrame(films_data)
    
    # Save detailed results
    output_path = os.path.join(PROJECT_ROOT, 'data', 'results', 'romance_analysis_detailed.csv')
    df.to_csv(output_path, index=False)
    print(f"\nDetailed results saved to {output_path}")
    
    # Aggregate by decade
    decade_summary = df.groupby('decade').agg({
        'destiny_normalized': 'mean',
        'growth_normalized': 'mean',
        'title': 'count'  # Number of films per decade
    }).reset_index()
    decade_summary.rename(columns={'title': 'film_count'}, inplace=True)
    
    print("\n" + "="*60)
    print("DECADE SUMMARY")
    print("="*60)
    print(decade_summary.to_string(index=False))
    
    # Save summary
    summary_path = os.path.join(PROJECT_ROOT, 'data', 'results', 'romance_analysis_summary.csv')
    decade_summary.to_csv(summary_path, index=False)
    print(f"\nSummary saved to {summary_path}")
    
    # =================================================================
    # Visualization
    # =================================================================
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    # Plot both lines
    ax.plot(decade_summary['decade'], decade_summary['destiny_normalized'], 
            marker='o', linewidth=3, markersize=10,
            label='Destiny Language', 
            color='#e74c3c')
    ax.plot(decade_summary['decade'], decade_summary['growth_normalized'], 
            marker='s', linewidth=3, markersize=10,
            label='Growth Language', 
            color='#27ae60')
    
    # Styling
    ax.set_xlabel('Decade', fontsize=14, fontweight='bold')
    ax.set_ylabel('Frequency (per 10,000 words)', fontsize=14, fontweight='bold')
    ax.set_title('Evolution of Romantic Narratives in Films (1970-2015)', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.legend(fontsize=13, loc='upper left', framealpha=0.95)
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.set_xticks(decade_summary['decade'])
    
    # Add subtle background
    ax.set_facecolor('#f9f9f9')
    
    plt.tight_layout()
    viz_path = os.path.join(PROJECT_ROOT, 'data', 'results', 'romance_trends.png')
    plt.savefig(viz_path, dpi=300, bbox_inches='tight')
    print(f"\nVisualization saved to {viz_path}")
    plt.close()
    
    return df, decade_summary




if __name__ == '__main__':
    # Configuration: Change these to match your dataset
    DATASET_TYPE = 'cornell'  # or 'sketchengine'
    DATASET_PATH = os.path.join(PROJECT_ROOT, 'data', 'dataset')  # Cornell dataset is here
    
    df, summary = main(DATASET_TYPE, DATASET_PATH)
