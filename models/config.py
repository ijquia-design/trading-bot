import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("EXCHANGE_API_KEY")
SECRET_KEY = os.getenv("EXCHANGE_SECRET_KEY")
EXCHANGE = os.getenv("EXCHANGE", "binance")

# Validate required environment variables
if not API_KEY or not SECRET_KEY:
    import logging
    logging.warning("EXCHANGE_API_KEY and EXCHANGE_SECRET_KEY are not set. Using dummy values for demo.")
    API_KEY = "dummy_key"
    SECRET_KEY = "dummy_secret"

# --- Trading Parameters ---
# The symbol for the trading pair (e.g., 'BTC/USDT')
TRADING_SYMBOL = 'BTC/USDT'

# The timeframe for the candles (e.g., '1m', '5m', '1h', '1d')
TIMEFRAME = '1m'

# --- Strategy Parameters ---
# Example: Simple Moving Average (SMA) periods
SMA_SHORT_PERIOD = 10
SMA_LONG_PERIOD = 30
