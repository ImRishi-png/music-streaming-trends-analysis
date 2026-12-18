import sqlite3
import pandas as pd
from pathlib import Path

CLEAN_PATH = Path("data/cleaned_streams.csv")
DB_PATH = Path("data/music_trends.db")
QUERIES_PATH = Path("sql/queries.sql")

def run_analysis():
    df = pd.read_csv(CLEAN_PATH)
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("streams", conn, if_exists="replace", index=False)

    sql_text = QUERIES_PATH.read_text(encoding="utf-8")
    statements = [q.strip() for q in sql_text.split(";") if q.strip()]

    for idx, query in enumerate(statements, start=1):
        print(f"\n=== Query {idx} Result ===")
        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))

    conn.close()

if __name__ == "__main__":
    run_analysis()
