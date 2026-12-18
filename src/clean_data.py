import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/sample_streams.csv")
CLEAN_PATH = Path("data/cleaned_streams.csv")

def clean_dataset():
    df = pd.read_csv(RAW_PATH)
    df.drop_duplicates(subset=["track_id"], inplace=True)
    df.dropna(subset=["track_name", "artist", "streams", "likes"], inplace=True)

    df["streams"] = pd.to_numeric(df["streams"], errors="coerce").fillna(0).astype(int)
    df["likes"] = pd.to_numeric(df["likes"], errors="coerce").fillna(0).astype(int)
    df["duration_min"] = (df["duration_sec"] / 60).round(2)
    df["like_ratio_pct"] = ((df["likes"] / df["streams"]) * 100).round(2)

    df.to_csv(CLEAN_PATH, index=False)
    print(f"[Clean] Saved {len(df)} cleaned rows to {CLEAN_PATH}")

if __name__ == "__main__":
    clean_dataset()
