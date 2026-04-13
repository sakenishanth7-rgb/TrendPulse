# Task 4: Visualization using matplotlib

import pandas as pd
import matplotlib.pyplot as plt
import os

def short(t):
    return t[:50] + "..." if len(t) > 50 else t

def main():

    df = pd.read_csv("data/trends_analysed.csv")

    if not os.path.exists("outputs"):
        os.makedirs("outputs")

    # chart 1
    top = df.sort_values("score", ascending=False).head(10)

    titles = [short(x) for x in top["title"]]

    plt.figure()
    plt.barh(titles, top["score"])
    plt.title("Top 10 Stories")
    plt.xlabel("Score")
    plt.ylabel("Title")
    plt.gca().invert_yaxis()
    plt.savefig("outputs/chart1_top_stories.png")
    plt.show()

    # chart 2
    counts = df["category"].value_counts()

    plt.figure()
    plt.bar(counts.index, counts.values)
    plt.title("Stories per Category")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.savefig("outputs/chart2_categories.png")
    plt.show()

    # chart 3
    pop = df[df["is_popular"] == True]
    notp = df[df["is_popular"] == False]

    plt.figure()
    plt.scatter(pop["score"], pop["num_comments"], label="Popular")
    plt.scatter(notp["score"], notp["num_comments"], label="Not Popular")
    plt.title("Score vs Comments")
    plt.xlabel("Score")
    plt.ylabel("Comments")
    plt.legend()
    plt.savefig("outputs/chart3_scatter.png")
    plt.show()

    # dashboard
    fig, ax = plt.subplots(1,3, figsize=(15,5))

    ax[0].barh(titles, top["score"])
    ax[0].invert_yaxis()
    ax[0].set_title("Top")

    ax[1].bar(counts.index, counts.values)
    ax[1].set_title("Categories")

    ax[2].scatter(pop["score"], pop["num_comments"])
    ax[2].scatter(notp["score"], notp["num_comments"])
    ax[2].set_title("Scatter")

    plt.suptitle("TrendPulse Dashboard")
    plt.savefig("outputs/dashboard.png")
    plt.show()

    print("Charts saved in outputs/")

if __name__ == "__main__":
    main()
