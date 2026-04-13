# Task 3: Data Analysis using Pandas & NumPy
# TrendPulse Project
# This script analyzes CSV data and prints useful insights

import pandas as pd
import numpy as np
import os

DATA_FOLDER = "data"

def get_latest_csv_file():
    """Find the latest CSV file in data folder"""
    files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".csv")]
    if not files:
        print("No CSV files found.")
        return None
    files.sort(reverse=True)
    return os.path.join(DATA_FOLDER, files[0])


def main():
    print("Loading CSV data...")

    csv_file = get_latest_csv_file()
    if not csv_file:
        return

    try:
        df = pd.read_csv(csv_file)
    except Exception as e:
        print("Error reading CSV:", e)
        return

    print(f"Total records: {len(df)}")

    # 1. Average score per category
    print("\nAverage Score per Category:")
    avg_score = df.groupby("category")["score"].mean()
    print(avg_score)

    # 2. Most active author (who posted most stories)
    print("\nMost Active Author:")
    author_counts = df["author"].value_counts()
    print(author_counts.head(1))

    # 3. Category with highest total comments
    print("\nCategory with Highest Total Comments:")
    comments_sum = df.groupby("category")["num_comments"].sum()
    print(comments_sum.sort_values(ascending=False).head(1))

    # 4. Top 5 stories by score
    print("\nTop 5 Stories by Score:")
    top_stories = df.sort_values(by="score", ascending=False).head(5)
    print(top_stories[["title", "score", "category"]])

    # 5. NumPy usage example (basic stats)
    print("\nScore Statistics (NumPy):")
    scores = df["score"].to_numpy()
    print("Mean:", np.mean(scores))
    print("Max:", np.max(scores))
    print("Min:", np.min(scores))


# Run script
if __name__ == "__main__":
    main()