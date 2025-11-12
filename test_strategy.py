import unittest
import pandas as pd
from models.strategies import SMAStrategy
from models import config

class TestStrategy(unittest.TestCase):

    def setUp(self):
        self.strategy = SMAStrategy(config)

    def test_apply_indicators(self):
        # Create sample OHLCV data
        data = {
            'timestamp': pd.date_range('2023-01-01', periods=50, freq='1min'),
            'open': [100] * 50,
            'high': [101] * 50,
            'low': [99] * 50,
            'close': list(range(100, 150)),  # Increasing prices
            'volume': [1000] * 50
        }
        df = pd.DataFrame(data)
        result = self.strategy.apply_indicators(df)
        self.assertIn('sma_short', result.columns)
        self.assertIn('sma_long', result.columns)
        # Check that SMA are calculated
        self.assertFalse(result['sma_short'].isna().all())
        self.assertFalse(result['sma_long'].isna().all())

    def test_buy_signal(self):
        # Mock data where short crosses above long
        data = {
            'timestamp': pd.date_range('2023-01-01', periods=35, freq='1min'),
            'open': [100] * 35,
            'high': [101] * 35,
            'low': [99] * 35,
            'close': [100] * 35,
            'volume': [1000] * 35,
            'sma_short': [100] * 34 + [105],  # Previous 100 <= 102, current 105 > 102
            'sma_long': [102] * 35
        }
        df = pd.DataFrame(data)
        signal = self.strategy.generate_signal(df)
        self.assertEqual(signal, 'buy')

    def test_sell_signal(self):
        # Mock data where short crosses below long
        data = {
            'timestamp': pd.date_range('2023-01-01', periods=35, freq='1min'),
            'open': [100] * 35,
            'high': [101] * 35,
            'low': [99] * 35,
            'close': [100] * 35,
            'volume': [1000] * 35,
            'sma_short': [105] * 34 + [100],  # Previous 105 >= 102, current 100 < 102
            'sma_long': [102] * 35
        }
        df = pd.DataFrame(data)
        signal = self.strategy.generate_signal(df)
        self.assertEqual(signal, 'sell')

    def test_hold_signal(self):
        # No crossover
        data = {
            'timestamp': pd.date_range('2023-01-01', periods=35, freq='1min'),
            'open': [100] * 35,
            'high': [101] * 35,
            'low': [99] * 35,
            'close': [100] * 35,
            'volume': [1000] * 35,
            'sma_short': [100] * 35,
            'sma_long': [100] * 35
        }
        df = pd.DataFrame(data)
        signal = self.strategy.generate_signal(df)
        self.assertEqual(signal, 'hold')

if __name__ == '__main__':
    unittest.main()