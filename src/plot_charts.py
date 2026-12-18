import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

CLEAN_PATH = Path("data/cleaned_streams.csv")
OUT_DIR = Path("outputs")

def generate_charts():
    OUT_DIR.mkdir(exist_ok=True)
    df = pd.read_csv(CLEAN_PATH)
    sns.set_theme(style="whitegrid")

    # Chart 1: Total Streams by Genre
    plt.figure(figsize=(8, 4.5))
    genre_streams = df.groupby("genre")["streams"].sum().sort_values(ascending=False) / 1e6
    sns.barplot(x=genre_streams.index, y=genre_streams.values, palette="Greys_r")
    plt.title("Total Streams by Genre (Millions)")
    plt.ylabel("Streams (M)")
    plt.xlabel("Genre")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "streams_by_genre.png", dpi=150)
    plt.close()

    # Chart 2: Engagement (Like Ratio %) by Track
    plt.figure(figsize=(9, 4.5))
    top_df = df.sort_values("like_ratio_pct", ascending=False)
    sns.barplot(data=top_df, x="like_ratio_pct", y="track_name", palette="Greys_r")
    plt.title("Listener Engagement: Like-to-Stream Ratio (%)")
    plt.xlabel("Like Ratio (%)")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "engagement_ratio.png", dpi=150)
    plt.close()

    print(f"[Charts] Saved plots to {OUT_DIR}/")

if __name__ == "__main__":
    generate_charts()
