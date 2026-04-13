# Task 1: Fetch data from HackerNews API

import requests
import json
import time
import os
from datetime import datetime

# API links
top_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
item_url = "https://hacker-news.firebaseio.com/v0/item/{}.json"

headers = {"User-Agent": "TrendPulse/1.0"}

# keywords for categories
categories = {
    "technology": ["ai","software","tech","code","computer","data","cloud","api","gpu","llm"],
    "worldnews": ["war","government","country","president","election","climate","attack","global"],
    "sports": ["nfl","nba","fifa","sport","game","team","player","league","championship"],
    "science": ["research","study","space","physics","biology","discovery","nasa","genome"],
    "entertainment": ["movie","film","music","netflix","game","book","show","award","streaming"]
}

# function to check category
def find_category(title):
    title = title.lower()
    for c in categories:
        for word in categories[c]:
            if word in title:
                return c
    return None

def main():
    collected = []
    count = {c: 0 for c in categories}

    # get top 500 ids
    try:
        r = requests.get(top_url, headers=headers)
        ids = r.json()[:500]
    except:
        print("Error fetching ids")
        return

    # loop category wise
    for cat in categories:
        print("Processing:", cat)

        for sid in ids:
            if count[cat] >= 25:
                break

            try:
                r = requests.get(item_url.format(sid), headers=headers)
                data = r.json()

                if not data or "title" not in data:
                    continue

                title = data["title"]
                if find_category(title) == cat:
                    record = {
                        "post_id": data.get("id"),
                        "title": title,
                        "category": cat,
                        "score": data.get("score", 0),
                        "num_comments": data.get("descendants", 0),
                        "author": data.get("by", "unknown"),
                        "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    }

                    collected.append(record)
                    count[cat] += 1

            except:
                print("Error with id:", sid)

        time.sleep(2)

    # save file
    if not os.path.exists("data"):
        os.makedirs("data")

    name = "data/trends_" + datetime.now().strftime("%Y%m%d") + ".json"

    with open(name, "w") as f:
        json.dump(collected, f, indent=4)

    print("Collected", len(collected), "stories")
    print("Saved to", name)

if __name__ == "__main__":
    main()
