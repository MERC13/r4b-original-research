"""
Test script to verify the analysis works on the test corpus.
"""
import os
from main import main

# Get project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Run on test data
test_path = os.path.join(PROJECT_ROOT, 'test_cornell_corpus')
df, summary = main(dataset_type='cornell', dataset_path=test_path)

print("\n" + "="*60)
print("VERIFICATION COMPLETE")
print("="*60)
print(f"Total films analyzed: {len(df)}")
print(f"Decades covered: {sorted(df['decade'].unique())}")

