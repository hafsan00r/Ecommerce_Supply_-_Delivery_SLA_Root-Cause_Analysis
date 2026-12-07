import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

conn = sqlite3.connect(BASE_DIR / "Database.db")

files_to_load = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "sellers": "olist_sellers_dataset.csv"
}

for table_name, filename in files_to_load.items():
    df = pd.read_csv(BASE_DIR / filename)

    df.to_sql(
        table_name,
        conn,
        if_exists="replace",
        index=False
    )

    print(f"Loaded '{table_name}' ({len(df):,} rows)")

conn.close()

print("Done! Loaded into Database.db")