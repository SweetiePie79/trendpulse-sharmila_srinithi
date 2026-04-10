import pandas as pd
import matplotlib.pyplot as plt
import os

def shorten_title(title, max_length=50):
    """Shortens long titles for better display in charts."""
    return title if len(title) <= max_length else title[:47] + "..."

def main():
    # -------------------------------
    # 1. LOAD DATA + SETUP
    # -------------------------------
    file_path = os.path.join("data", "trends_analysed.csv")

    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print(f"Error loading CSV: {e}")
        return

    # Create outputs folder
    os.makedirs("outputs", exist_ok=True)

    # -------------------------------
    # 2. CHART 1: TOP 10 STORIES
    # -------------------------------
    top10 = df.sort_values(by="score", ascending=False).head(10)

    # Shorten titles
    top10["short_title"] = top10["title"].apply(shorten_title)

    plt.figure(figsize=(10, 6))
    plt.barh(top10["short_title"], top10["score"])
    plt.gca().invert_yaxis()  # Highest score on top

    plt.title("Top 10 Stories by Score")
    plt.xlabel("Score")
    plt.ylabel("Story Title")

    plt.tight_layout()
    plt.savefig("outputs/chart1_top_stories.png")
    plt.close()

    # -------------------------------
    # 3. CHART 2: STORIES PER CATEGORY
    # -------------------------------
    category_counts = df["category"].value_counts()

    plt.figure(figsize=(8, 5))
    plt.bar(category_counts.index, category_counts.values,
            color=["blue", "green", "red", "purple", "orange"])

    plt.title("Stories per Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Stories")

    plt.tight_layout()
    plt.savefig("outputs/chart2_categories.png")
    plt.close()

    # -------------------------------
    # 4. CHART 3: SCATTER PLOT
    # -------------------------------
    plt.figure(figsize=(8, 6))

    # Separate popular vs non-popular
    popular = df[df["is_popular"] == True]
    not_popular = df[df["is_popular"] == False]

    plt.scatter(popular["score"], popular["num_comments"],
                color="green", label="Popular", alpha=0.6)

    plt.scatter(not_popular["score"], not_popular["num_comments"],
                color="red", label="Not Popular", alpha=0.6)

    plt.title("Score vs Number of Comments")
    plt.xlabel("Score")
    plt.ylabel("Number of Comments")
    plt.legend()

    plt.tight_layout()
    plt.savefig("outputs/chart3_scatter.png")
    plt.close()

    # -------------------------------
    # BONUS: DASHBOARD
    # -------------------------------
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # Chart 1 in dashboard
    axes[0].barh(top10["short_title"], top10["score"])
    axes[0].invert_yaxis()
    axes[0].set_title("Top Stories")
    axes[0].set_xlabel("Score")

    # Chart 2 in dashboard
    axes[1].bar(category_counts.index, category_counts.values,
                color=["blue", "green", "red", "purple", "orange"])
    axes[1].set_title("Categories")
    axes[1].set_xlabel("Category")

    # Chart 3 in dashboard
    axes[2].scatter(popular["score"], popular["num_comments"],
                    color="green", label="Popular", alpha=0.6)
    axes[2].scatter(not_popular["score"], not_popular["num_comments"],
                    color="red", label="Not Popular", alpha=0.6)
    axes[2].set_title("Score vs Comments")
    axes[2].set_xlabel("Score")
    axes[2].set_ylabel("Comments")
    axes[2].legend()

    plt.suptitle("TrendPulse Dashboard")

    plt.tight_layout()
    plt.savefig("outputs/dashboard.png")
    plt.close()

    print("All charts saved in outputs/ folder.")

if __name__ == "__main__":
    main()