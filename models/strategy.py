import pandas as pd
import config
import logging

def simple_moving_average_strategy(df):
    """
    A simple moving average crossover strategy.
    
    Args:
        df (pd.DataFrame): DataFrame with OHLCV data and 'sma_short' and 'sma_long' columns.

    Returns:
        str: 'buy', 'sell', or 'hold'
    """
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

def apply_indicators(df):
    """
    Applies technical indicators to the DataFrame.
    """
    df['sma_short'] = df['close'].rolling(window=config.SMA_SHORT_PERIOD).mean()
    df['sma_long'] = df['close'].rolling(window=config.SMA_LONG_PERIOD).mean()
    return df
