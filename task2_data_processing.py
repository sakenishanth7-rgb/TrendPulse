# Task 2: Clean JSON and convert to CSV

import pandas as pd
import os

def main():

    files = [f for f in os.listdir("data") if f.endswith(".json")]
    files.sort(reverse=True)

    path = "data/" + files[0]

    df = pd.read_json(path)
    print("Loaded", len(df), "stories from", path)

    # remove duplicates
    df = df.drop_duplicates("post_id")
    print("After removing duplicates:", len(df))

    # remove nulls
    df = df.dropna(subset=["post_id","title","score"])
    print("After removing nulls:", len(df))

    # fix types
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    # remove low score
    df = df[df["score"] >= 5]
    print("After removing low scores:", len(df))

    # clean title
    df["title"] = df["title"].str.strip()

    # save csv
    out = "data/trends_clean.csv"
    df.to_csv(out, index=False)

    print("\nSaved", len(df), "rows to", out)

    print("\nStories per category:")
    print(df["category"].value_counts())

if __name__ == "__main__":
    main()
