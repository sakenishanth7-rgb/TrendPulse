# Task 2: Clean Data & Save as CSV
# TrendPulse Project
# This script loads JSON, cleans it, and saves CSV using Pandas

import pandas as pd
import os

DATA_FOLDER = "data"

def main():

    # STEP 1: Load JSON
    files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".json")]

    if not files:
        print("No JSON file found")
        return

    files.sort(reverse=True)
    file_path = os.path.join(DATA_FOLDER, files[0])

    df = pd.read_json(file_path)

    print(f"Loaded {len(df)} stories from {file_path}")

    # STEP 2: Clean Data

    # Remove duplicates
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)}")

    # Remove missing values
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    # Fix types
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    # Remove low quality
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}")

    # Clean title
    df["title"] = df["title"].str.strip()

    # STEP 3: Save CSV
    output = os.path.join(DATA_FOLDER, "trends_clean.csv")
    df.to_csv(output, index=False)

    print(f"\nSaved {len(df)} rows to {output}")

    # Summary
    print("\nStories per category:")
    print(df["category"].value_counts())


if __name__ == "__main__":
    main()
