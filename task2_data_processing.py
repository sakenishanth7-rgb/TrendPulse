# Task 2: Data Processing (JSON → Clean → CSV)
# TrendPulse Project
# This script loads JSON data, cleans it, and saves it as CSV

import json
import csv
import os

# File path (make sure it matches your Task 1 output)
DATA_FOLDER = "data"

def get_latest_json_file():
    """Find the latest JSON file in the data folder"""
    files = [f for f in os.listdir(DATA_FOLDER) if f.endswith(".json")]
    if not files:
        print("No JSON files found in data/ folder.")
        return None
    files.sort(reverse=True)  # latest file first
    return os.path.join(DATA_FOLDER, files[0])


def clean_data(stories):
    """Clean and validate data"""
    cleaned = []

    for story in stories:
        try:
            # Remove entries with missing important fields
            if not story.get("title") or not story.get("post_id"):
                continue

            # Clean title (strip spaces)
            story["title"] = story["title"].strip()

            # Ensure numeric fields are valid
            story["score"] = int(story.get("score", 0))
            story["num_comments"] = int(story.get("num_comments", 0))

            cleaned.append(story)

        except Exception as e:
            print("Error cleaning record:", e)
            continue

    return cleaned


def save_to_csv(data, filename):
    """Save cleaned data to CSV file"""
    fields = ["post_id", "title", "category", "score", "num_comments", "author", "collected_at"]

    try:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(data)

        print(f"CSV file saved: {filename}")

    except Exception as e:
        print("Error saving CSV:", e)


def main():
    print("Loading JSON data...")

    json_file = get_latest_json_file()
    if not json_file:
        return

    try:
        with open(json_file, "r", encoding="utf-8") as f:
            stories = json.load(f)
    except Exception as e:
        print("Error reading JSON file:", e)
        return

    print(f"Loaded {len(stories)} records.")

    # Clean data
    cleaned_data = clean_data(stories)
    print(f"Cleaned data: {len(cleaned_data)} records remaining.")

    # Output CSV filename
    csv_file = json_file.replace(".json", ".csv")

    # Save CSV
    save_to_csv(cleaned_data, csv_file)


# Run script
if __name__ == "__main__":
    main()