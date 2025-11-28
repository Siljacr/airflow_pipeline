import psycopg2
from datetime import datetime
import random

DB_CONFIG = {
    "host": "postgres",
    "database": "stocksdb",
    "user": "airflow",
    "password": "airflow",
    "port": 5432
}

def fetch_stock_price(symbol="AAPL"):
    # Mock stock price (replace with real API if needed)
    return round(random.uniform(100, 500), 2)

def store_stock_data(symbol, price):
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO stock_data (symbol, price) VALUES (%s, %s)",
        (symbol, price)
    )
    conn.commit()
    cur.close()
    conn.close()

def fetch_and_store(symbol="AAPL"):
    price = fetch_stock_price(symbol)
    store_stock_data(symbol, price)
    print(f"{datetime.now()}: Stored {symbol} at ${price}")

if __name__ == "__main__":
    fetch_and_store()
