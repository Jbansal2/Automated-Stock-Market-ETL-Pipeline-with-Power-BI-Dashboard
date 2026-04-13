import pandas as pd
from sqlalchemy import create_engine, text
import logging

logger = logging.getLogger(__name__)


def get_engine(db_url: str):
    return create_engine(db_url, pool_pre_ping=True)


def load_to_db(df: pd.DataFrame, db_url: str):
    """
    Load transformed data into PostgreSQL.
    Uses INSERT ... ON CONFLICT DO NOTHING to avoid duplicates.
    """
    engine = get_engine(db_url)

    inserted = 0
    skipped = 0

    with engine.begin() as conn:
        for _, row in df.iterrows():
            try:
                result = conn.execute(
                    text("""
                        INSERT INTO stock_prices 
                            (timestamp, symbol, open, high, low, close, volume, price_change_pct, price_range)
                        VALUES 
                            (:timestamp, :symbol, :open, :high, :low, :close, :volume, :price_change_pct, :price_range)
                        ON CONFLICT (timestamp, symbol) DO NOTHING
                    """),
                    row.to_dict()
                )
                if result.rowcount > 0:
                    inserted += 1
                else:
                    skipped += 1
            except Exception as e:
                logger.error(f"Row insert error: {e}")
                continue

    logger.info(f"Load complete. Inserted: {inserted} | Skipped (duplicates): {skipped}")
    return inserted, skipped
