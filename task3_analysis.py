# Task 3: Analysis using Pandas and NumPy

import pandas as pd
import numpy as np

def main():

    df = pd.read_csv("data/trends_clean.csv")

    print("Loaded data:", df.shape)

    print("\nFirst 5 rows:")
    print(df.head())

    avg_score = df["score"].mean()
    avg_comments = df["num_comments"].mean()

    print("\nAverage score:", avg_score)
    print("Average comments:", avg_comments)

    print("\n--- NumPy Stats ---")

    scores = df["score"].to_numpy()

    print("Mean:", np.mean(scores))
    print("Median:", np.median(scores))
    print("Std:", np.std(scores))
    print("Max:", np.max(scores))
    print("Min:", np.min(scores))

    # most category
    cat = df["category"].value_counts().idxmax()
    count = df["category"].value_counts().max()
    print("\nMost stories in:", cat, "(", count, ")")

    # most comments
    idx = np.argmax(df["num_comments"].to_numpy())
    row = df.iloc[idx]

    print("\nMost commented story:", row["title"], "-", row["num_comments"])

    # new columns
    df["engagement"] = df["num_comments"] / (df["score"] + 1)
    df["is_popular"] = df["score"] > avg_score

    df.to_csv("data/trends_analysed.csv", index=False)

    print("\nSaved to data/trends_analysed.csv")

if __name__ == "__main__":
    main()
