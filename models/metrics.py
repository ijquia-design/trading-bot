import logging

class TradingMetrics:
    """
    Class to track trading performance metrics.
    """
    def __init__(self):
        self.total_trades = 0
        self.winning_trades = 0
        self.losing_trades = 0
        self.total_profit = 0.0
        self.current_position = None
        self.entry_price = None

    def open_position(self, side, price):
        if self.current_position is None:
            self.current_position = side
            self.entry_price = price
            logging.info(f"Opened {side} position at {price}")

    def close_position(self, price):
        if self.current_position:
            profit = (price - self.entry_price) if self.current_position == 'long' else (self.entry_price - price)
            self.total_profit += profit
            self.total_trades += 1
            if profit > 0:
                self.winning_trades += 1
            else:
                self.losing_trades += 1
            logging.info(f"Closed {self.current_position} position at {price}, Profit: {profit:.2f}")
            self.current_position = None
            self.entry_price = None

    def get_summary(self):
        win_rate = (self.winning_trades / self.total_trades * 100) if self.total_trades > 0 else 0
        return {
            'total_trades': self.total_trades,
            'winning_trades': self.winning_trades,
            'losing_trades': self.losing_trades,
            'total_profit': self.total_profit,
            'win_rate': win_rate
        }