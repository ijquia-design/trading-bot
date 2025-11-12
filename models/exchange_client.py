import ccxt
from . import config
import pandas as pd
import time
import logging

def get_exchange_client():
    """
    Initializes and returns the ccxt exchange client.
    Uses paper trading if the exchange supports it.
    """
    max_retries = 3
    for attempt in range(max_retries):
        try:
            exchange = getattr(ccxt, config.EXCHANGE)({
                'apiKey': config.API_KEY,
                'secret': config.SECRET_KEY,
                'options': {
                    'defaultType': 'future',  # Or 'spot'
                },
            })
            # --- Paper Trading Setup ---
            # Many exchanges require a specific sandbox URL or testnet mode.
            # This is a common way to enable it.
            # Check the ccxt documentation for your specific exchange.
            exchange.set_sandbox_mode(True)

            logging.info("Successfully connected to the exchange in sandbox mode.")
            return exchange
        except Exception as e:
            logging.warning(f"Attempt {attempt+1} failed to connect: {e}")
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                logging.error(f"Failed to connect after {max_retries} attempts")
                return None

def fetch_ohlcv(exchange, symbol, timeframe, limit=100):
    """
    Fetches historical OHLCV data from the exchange.
    """
    max_retries = 3
    for attempt in range(max_retries):
        try:
            ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
            df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
            df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
            return df
        except Exception as e:
            logging.warning(f"Attempt {attempt+1} failed to fetch OHLCV: {e}")
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                logging.error(f"Failed to fetch OHLCV after {max_retries} attempts")
                return None

