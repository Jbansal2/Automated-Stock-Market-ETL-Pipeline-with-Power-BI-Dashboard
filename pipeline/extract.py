import yfinance as yf
import pandas as pd
import logging

logger = logging.getLogger(__name__)


def fetch_data(symbols: list) -> pd.DataFrame:
    """
    Fetch last 7 days of hourly OHLCV data for given symbols.
    Returns a combined DataFrame.
    """
    all_data = []

    for symbol in symbols:
        try:
            logger.info(f"Fetching data for {symbol}...")
            ticker = yf.Ticker(symbol)
            df = ticker.history(period="7d", interval="1h")

            if df.empty:
                logger.warning(f"No data returned for {symbol}, skipping.")
                continue

            df["symbol"] = symbol
            df.reset_index(inplace=True)
            all_data.append(df)
            logger.info(f"  -> {len(df)} rows fetched for {symbol}")

        except Exception as e:
            logger.error(f"Error fetching {symbol}: {e}")
            continue

    if not all_data:
        raise ValueError("No data fetched for any symbol.")

    combined = pd.concat(all_data, ignore_index=True)
    logger.info(f"Total rows fetched: {len(combined)}")
    return combined
