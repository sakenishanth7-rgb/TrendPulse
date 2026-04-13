# Task 1: Fetch Data from HackerNews API
# TrendPulse Project
# This script collects trending stories, categorizes them, and saves to JSON

import requests
import time
import json
import os
from datetime import datetime

# Base URLs
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# Header (required)
headers = {"User-Agent": "TrendPulse/1.0"}

# Categories with keywords
categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

# Function to assign category
def get_category(title):
    title = title.lower()
    for category, keywords in categories.items():
        for word in keywords:
            if word in title:
                return category
    return None  # ignore if no category matches


def main():
    all_stories = []
    category_count = {cat: 0 for cat in categories}

    print("Fetching top stories...")

    try:
        response = requests.get(TOP_STORIES_URL, headers=headers)
        story_ids = response.json()[:500]  # first 500
    except Exception as e:
        print("Error fetching top stories:", e)
        return

    print("Processing stories...")

    for cat in categories:
        print(f"\nProcessing category: {cat}")

        for story_id in story_ids:
            if category_count[cat] >= 25:
                break  # limit per category

            try:
                res = requests.get(ITEM_URL.format(story_id), headers=headers)
                story = res.json()

                # Skip if invalid
                if story is None or "title" not in story:
                    continue

                title = story["title"]
                assigned_category = get_category(title)

                # Only collect if it matches current category
                if assigned_category == cat:
                    data = {
                        "post_id": story.get("id"),
                        "title": title,
                        "category": cat,
                        "score": story.get("score", 0),
                        "num_comments": story.get("descendants", 0),
                        "author": story.get("by", "unknown"),
                        "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }

                    all_stories.append(data)
                    category_count[cat] += 1

            except Exception as e:
                print(f"Error fetching story {story_id}: {e}")
                continue

        # Wait 2 seconds AFTER each category
        time.sleep(2)

    # Create data folder if not exists
    if not os.path.exists("data"):
        os.makedirs("data")

    # File name with date
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    # Save to JSON
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(all_stories, f, indent=4)

        print(f"\nCollected {len(all_stories)} stories.")
        print(f"Saved to {filename}")

    except Exception as e:
        print("Error saving file:", e)


# Run script
if __name__ == "__main__":
    main()