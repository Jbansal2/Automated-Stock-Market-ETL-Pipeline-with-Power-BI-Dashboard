import os

SYMBOLS = ["AAPL", "GOOGL", "MSFT", "BTC-USD", "ETH-USD"]

FETCH_INTERVAL_MINUTES = 15

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "stockdb")
DB_USER = os.getenv("DB_USER", "stockuser")
DB_PASS = os.getenv("DB_PASS", "stockpass")

DB_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
