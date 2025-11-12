import pandas as pd
import logging
from abc import ABC, abstractmethod

class BaseStrategy(ABC):
    """
    Base class for trading strategies.
    """
    def __init__(self, config):
        self.config = config

    @abstractmethod
    def apply_indicators(self, df):
        pass

    @abstractmethod
    def generate_signal(self, df):
        pass

class SMAStrategy(BaseStrategy):
    """
    Simple Moving Average crossover strategy.
    """
    def apply_indicators(self, df):
        df['sma_short'] = df['close'].rolling(window=self.config.SMA_SHORT_PERIOD).mean()
        df['sma_long'] = df['close'].rolling(window=self.config.SMA_LONG_PERIOD).mean()
        return df

    def generate_signal(self, df):
        latest_row = df.iloc[-1]
        previous_row = df.iloc[-2]

        # Validate data
        if (pd.isna(latest_row['sma_short']) or pd.isna(latest_row['sma_long']) or
            pd.isna(previous_row['sma_short']) or pd.isna(previous_row['sma_long'])):
            logging.warning("NaN values in SMA indicators, holding position")
            return 'hold'

        # Crossover condition for buying
        if latest_row['sma_short'] > latest_row['sma_long'] and previous_row['sma_short'] <= previous_row['sma_long']:
            return 'buy'

        # Crossover condition for selling
        if latest_row['sma_short'] < latest_row['sma_long'] and previous_row['sma_short'] >= previous_row['sma_long']:
            return 'sell'

        return 'hold'