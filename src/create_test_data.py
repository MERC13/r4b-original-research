"""
Create dummy Cornell Movie-Dialogs Corpus structure for testing.
"""
import os

# Get project root directory
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create directory structure in project root
test_dir = os.path.join(PROJECT_ROOT, 'test_cornell_corpus')
os.makedirs(test_dir, exist_ok=True)

# Create movie_titles_metadata.txt
metadata = """m0 +++$+++ The Romance Test +++$+++ 1975 +++$+++ 8.0 +++$+++ 1000 +++$+++ ['romance']
m1 +++$+++ Destiny Love +++$+++ 1985 +++$+++ 7.5 +++$+++ 800 +++$+++ ['romance', 'drama']
m2 +++$+++ Growth Together +++$+++ 1995 +++$+++ 7.8 +++$+++ 900 +++$+++ ['romance']
m3 +++$+++ Modern Love +++$+++ 2005 +++$+++ 8.2 +++$+++ 1200 +++$+++ ['romance', 'comedy']
m4 +++$+++ Future Hearts +++$+++ 2015 +++$+++ 7.9 +++$+++ 950 +++$+++ ['romance']
"""

with open(os.path.join(test_dir, 'movie_titles_metadata.txt'), 'w', encoding='iso-8859-1') as f:
    f.write(metadata.strip())

# Create movie_lines.txt with varying keyword densities
lines = """L0 +++$+++ C0 +++$+++ m0 +++$+++ JOHN +++$+++ You are my soulmate, we are meant to be together.
L1 +++$+++ C1 +++$+++ m0 +++$+++ MARY +++$+++ I believe in fate and destiny brought us together.
L2 +++$+++ C0 +++$+++ m0 +++$+++ JOHN +++$+++ You are the one, perfect for me.
L3 +++$+++ C1 +++$+++ m1 +++$+++ JANE +++$+++ We are soulmates, meant to be, the one and only.
L4 +++$+++ C2 +++$+++ m1 +++$+++ MARK +++$+++ Destiny and fate have written us in the stars.
L5 +++$+++ C1 +++$+++ m1 +++$+++ JANE +++$+++ You are my perfect match, my soul mate.
L6 +++$+++ C3 +++$+++ m2 +++$+++ SARAH +++$+++ We need to work on this, make an effort.
L7 +++$+++ C4 +++$+++ m2 +++$+++ TOM +++$+++ Let's try to understand each other and compromise.
L8 +++$+++ C3 +++$+++ m2 +++$+++ SARAH +++$+++ Communication and commitment are important. We should choose to grow together.
L9 +++$+++ C4 +++$+++ m2 +++$+++ TOM +++$+++ I am choosing you, it's my decision to make it work.
L10 +++$+++ C5 +++$+++ m3 +++$+++ LISA +++$+++ I choose you every day, we learn from each other.
L11 +++$+++ C6 +++$+++ m3 +++$+++ ALEX +++$+++ Our relationship takes work and effort.
L12 +++$+++ C5 +++$+++ m3 +++$+++ LISA +++$+++ We compromise and communicate well.
L13 +++$+++ C7 +++$+++ m4 +++$+++ EMMA +++$+++ Relationships require commitment and choosing each other.
L14 +++$+++ C8 +++$+++ m4 +++$+++ RYAN +++$+++ We grow together through understanding and effort.
L15 +++$+++ C7 +++$+++ m4 +++$+++ EMMA +++$+++ I decide to work on us, that's my choice.
"""

with open(os.path.join(test_dir, 'movie_lines.txt'), 'w', encoding='iso-8859-1') as f:
    f.write(lines.strip())

print(f"Test Cornell corpus created in '{test_dir}'")
print("- movie_titles_metadata.txt: 5 movies from 1975-2015")
print("- movie_lines.txt: 16 dialogue lines with varying destiny/growth keywords")
