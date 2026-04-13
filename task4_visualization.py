# Task 4: Data Visualization using Matplotlib
# TrendPulse Project
# This script visualizes insights from the CSV data

import pandas as pd
import matplotlib.pyplot as plt
import os

DATA_FOLDER = "data"

def get_latest_csv_file():
    """Find latest CSV file"""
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

    # 1. Bar Chart - Average Score per Category
    avg_score = df.groupby("category")["score"].mean()

    plt.figure()
    avg_score.plot(kind="bar")
    plt.title("Average Score per Category")
    plt.xlabel("Category")
    plt.ylabel("Average Score")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    # 2. Pie Chart - Category Distribution
    category_count = df["category"].value_counts()

    plt.figure()
    category_count.plot(kind="pie", autopct='%1.1f%%')
    plt.title("Category Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

    # 3. Line Chart - Top 10 Scores
    top_scores = df.sort_values(by="score", ascending=False).head(10)

    plt.figure()
    plt.plot(top_scores["score"].values)
    plt.title("Top 10 Story Scores")
    plt.xlabel("Rank")
    plt.ylabel("Score")
    plt.tight_layout()
    plt.show()


# Run script
if __name__ == "__main__":
    main()