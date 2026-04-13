import pandas as pd
import logging

logger = logging.getLogger(__name__)


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean, validate, and enrich raw Yahoo Finance data.
    """
    logger.info("Starting transformation...")

    # Keep only required columns
    cols_needed = ["Datetime", "symbol", "Open", "High", "Low", "Close", "Volume"]

    # yfinance sometimes returns 'Datetime' or 'Date' depending on interval
    if "Datetime" not in df.columns and "Date" in df.columns:
        df.rename(columns={"Date": "Datetime"}, inplace=True)

    df = df[cols_needed].copy()

    # Rename to lowercase
    df.columns = ["timestamp", "symbol", "open", "high", "low", "close", "volume"]

    # Drop rows with nulls
    before = len(df)
    df.dropna(inplace=True)
    after = len(df)
    if before != after:
        logger.warning(f"Dropped {before - after} rows with null values.")

    # Normalize timestamp to UTC
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)

    # Remove timezone info for PostgreSQL TIMESTAMP compatibility
    df["timestamp"] = df["timestamp"].dt.tz_localize(None)

    # Round numeric values
    for col in ["open", "high", "low", "close"]:
        df[col] = df[col].round(4)

    # Derived features
    df["price_change_pct"] = ((df["close"] - df["open"]) / df["open"] * 100).round(2)
    df["price_range"] = (df["high"] - df["low"]).round(4)

    # Validate: close price should be > 0
    invalid = df[df["close"] <= 0]
    if not invalid.empty:
        logger.warning(f"Removing {len(invalid)} rows with invalid close price.")
        df = df[df["close"] > 0]

    logger.info(f"Transformation complete. {len(df)} clean rows ready.")
    return df
