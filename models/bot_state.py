import threading
from .metrics import TradingMetrics

class BotState:
    """
    Shared state for the bot and API.
    """
    def __init__(self):
        self.is_running = False
        self.metrics = TradingMetrics()
        self.current_data = None  # Latest OHLCV DataFrame
        self.config = None
        self.lock = threading.Lock()

    def update_data(self, df):
        with self.lock:
            self.current_data = df

    def get_data(self):
        with self.lock:
            return self.current_data

    def get_metrics(self):
        with self.lock:
            return self.metrics.get_summary()

    def set_running(self, status):
        with self.lock:
            self.is_running = status