import requests
import time
import json
import os
from datetime import datetime

# Base API URLs
TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# Header as required
headers = {"User-Agent": "TrendPulse/1.0"}

# Category keyword mapping
CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

# Function to assign category based on title
def categorize(title):
    title_lower = title.lower()
    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title_lower:
                return category
    return None  # Ignore if no category matches

def main():
    try:
        # Step 1: Fetch top story IDs
        response = requests.get(TOP_STORIES_URL, headers=headers)
        response.raise_for_status()
        story_ids = response.json()[:500]  # First 500 IDs
    except Exception as e:
        print(f"Failed to fetch top stories: {e}")
        return

    # Store collected stories
    collected = []

    # Track count per category
    category_counts = {cat: 0 for cat in CATEGORIES.keys()}

    # Current timestamp
    collected_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Loop through each category separately (required for sleep logic)
    for category in CATEGORIES.keys():
        for story_id in story_ids:

            # Stop if we already have 25 for this category
            if category_counts[category] >= 25:
                break

            try:
                res = requests.get(ITEM_URL.format(story_id), headers=headers)
                res.raise_for_status()
                story = res.json()

                # Skip if story data missing
                if not story or "title" not in story:
                    continue

                # Assign category
                story_category = categorize(story["title"])

                # Only collect if it matches current category
                if story_category != category:
                    continue

                # Extract required fields
                data = {
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": story_category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": collected_at
                }

                collected.append(data)
                category_counts[category] += 1

            except Exception as e:
                print(f"Failed to fetch story {story_id}: {e}")
                continue

        # Sleep AFTER each category loop (not per request)
        time.sleep(2)

    # Ensure data directory exists
    os.makedirs("data", exist_ok=True)

    # Create filename with date
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    # Save to JSON file
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(collected, f, indent=4)

    # Print result
    print(f"Collected {len(collected)} stories. Saved to {filename}")

if __name__ == "__main__":
    main()