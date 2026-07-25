import pandas as pd

# Load dataset
csv_file = "candidate_test_dataset.csv"

try:
    df = pd.read_csv(csv_file)
    print("✅ Successfully loaded dataset!\n")

    print("=== DATASET OVERVIEW ===")
    print(f"Shape (Rows, Columns): {df.shape}\n")

    print("=== COLUMN INFO & DATA TYPES ===")
    print(df.info())

    print("\n=== MISSING VALUES COUNT ===")
    print(df.isnull().sum())

    print("\n=== FIRST 5 ROWS ===")
    print(df.head())

except FileNotFoundError:
    print(f"❌ Error: '{csv_file}' not found. Make sure the file is in your project root folder!")