# Task 1: Fetch Data from HackerNews API
# TrendPulse Project
# This script collects trending stories, categorizes them, and saves to JSON

import requests
import time
import json
import os
from datetime import datetime

# API URLs
TOP_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# Header
headers = {"User-Agent": "TrendPulse/1.0"}

# Categories with keywords
categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

# Function to find category
def get_category(title):
    title = title.lower()
    for cat, words in categories.items():
        for word in words:
            if word in title:
                return cat
    return None


def main():
    all_data = []
    count = {c: 0 for c in categories}

    print("Fetching top stories...")

    try:
        response = requests.get(TOP_URL, headers=headers)
        ids = response.json()[:500]
    except Exception as e:
        print("Error fetching top stories:", e)
        return

    # Loop category-wise
    for cat in categories:
        print(f"\nProcessing category: {cat}")

        for story_id in ids:
            if count[cat] >= 25:
                break

            try:
                res = requests.get(ITEM_URL.format(story_id), headers=headers)
                story = res.json()

                if not story or "title" not in story:
                    continue

                title = story["title"]
                category = get_category(title)

                if category == cat:
                    data = {
                        "post_id": story.get("id"),
                        "title": title,
                        "category": cat,
                        "score": story.get("score", 0),
                        "num_comments": story.get("descendants", 0),
                        "author": story.get("by", "unknown"),
                        "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }

                    all_data.append(data)
                    count[cat] += 1

            except Exception as e:
                print(f"Error fetching story {story_id}: {e}")
                continue

        # Sleep after each category
        time.sleep(2)

    # Create folder
    if not os.path.exists("data"):
        os.makedirs("data")

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    # Save JSON
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(all_data, f, indent=4)

    print(f"\nCollected {len(all_data)} stories.")
    print(f"Saved to {filename}")


if __name__ == "__main__":
    main()
