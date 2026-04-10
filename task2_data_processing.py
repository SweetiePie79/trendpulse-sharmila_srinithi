import pandas as pd
import os

def main():
    # Step 1: Find the JSON file inside data/
    data_folder = "data"
    files = [f for f in os.listdir(data_folder) if f.startswith("trends_") and f.endswith(".json")]

    if not files:
        print("No JSON file found in data/ folder.")
        return

    # Pick the latest file (sorted)
    files.sort()
    filepath = os.path.join(data_folder, files[-1])

    # Load JSON into DataFrame
    try:
        df = pd.read_json(filepath)
        print(f"Loaded {len(df)} stories from {filepath}")
    except Exception as e:
        print(f"Error loading JSON: {e}")
        return

    # -------------------------------
    # Step 2: CLEANING THE DATA
    # -------------------------------

    # 1. Remove duplicates based on post_id
    before = len(df)
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)}")

    # 2. Remove rows with missing critical values
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    # 3. Fix data types
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    # 4. Remove low-quality stories (score < 5)
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}")

    # 5. Strip whitespace from titles
    df["title"] = df["title"].str.strip()

    # -------------------------------
    # Step 3: SAVE CLEANED DATA
    # -------------------------------

    output_path = os.path.join(data_folder, "trends_clean.csv")

    try:
        df.to_csv(output_path, index=False)
        print(f"\nSaved {len(df)} rows to {output_path}")
    except Exception as e:
        print(f"Error saving CSV: {e}")
        return

    # -------------------------------
    # CATEGORY SUMMARY
    # -------------------------------
    print("\nStories per category:")
    print(df["category"].value_counts())


if __name__ == "__main__":
    main()