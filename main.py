import time
import logging
from models import config
from models import exchange_client
from models import strategies
from models import metrics
from models import bot_state
from models import database
from models import db_service
from api import start_api_thread

def timeframe_to_seconds(timeframe):
    """
    Convert timeframe string to seconds.
    e.g., '1m' -> 60, '5m' -> 300, '1h' -> 3600
    """
    unit = timeframe[-1]
    value = int(timeframe[:-1])
    if unit == 'm':
        return value * 60
    elif unit == 'h':
        return value * 3600
    elif unit == 'd':
        return value * 86400
    else:
        raise ValueError(f"Unsupported timeframe unit: {unit}")

def run_bot():
    """
    Main function to run the trading bot.
    """
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('trading_bot.log'),
            logging.StreamHandler()
        ]
    )
    logging.info("Starting trading bot...")

    # Initialize database
    database.init_database()
    logging.info("Database initialized")

    # Start API server in background
    start_api_thread()

    exchange = exchange_client.get_exchange_client()
    if not exchange:
        return

    logging.info(f"Bot configured for {config.TRADING_SYMBOL} on timeframe {config.TIMEFRAME}")

    strategy_instance = strategies.SMAStrategy(config)
    trading_metrics = metrics.TradingMetrics()

    # Set bot state
    bot_state.config = config
    bot_state.metrics = trading_metrics
    bot_state.set_running(True)

    while True:
        try:
            # 1. Fetch latest data
            ohlcv_df = exchange_client.fetch_ohlcv(
                exchange, 
                config.TRADING_SYMBOL, 
                config.TIMEFRAME,
                limit=config.SMA_LONG_PERIOD + 5 # Fetch enough data for indicators
            )

            if ohlcv_df is None or len(ohlcv_df) < config.SMA_LONG_PERIOD:
                logging.warning("Not enough data to process. Waiting...")
                time.sleep(60) # Wait for 1 minute before retrying
                continue

            # 2. Apply indicators
            ohlcv_df = strategy_instance.apply_indicators(ohlcv_df)

            # Save market data to database
            try:
                db_service.save_market_data(config.TRADING_SYMBOL, config.TIMEFRAME, ohlcv_df)
            except Exception as e:
                logging.warning(f"Failed to save market data: {e}")

            # Update shared data for API
            bot_state.update_data(ohlcv_df)

            # 3. Make a decision
            signal = strategy_instance.generate_signal(ohlcv_df)

            logging.info(f"Latest Close Price: {ohlcv_df.iloc[-1]['close']:.2f} | Signal: {signal.upper()}")

            # 4. Execute trade (Paper Trading)
            # In a real scenario, you would place orders here.
            # For this MVP, we just log the signal and manage position.
            current_price = ohlcv_df.iloc[-1]['close']
            if signal == 'buy' and trading_metrics.current_position is None:
                logging.info("EXECUTION: Placing PAPER BUY order. Opening LONG position.")
                trading_metrics.open_position('long', current_price)
                # Save trade to database
                try:
                    db_service.save_trade(
                        symbol=config.TRADING_SYMBOL,
                        side='buy',
                        price=current_price,
                        quantity=1.0,  # Fixed quantity for demo
                        strategy='SMA Crossover'
                    )
                except Exception as e:
                    logging.error(f"Failed to save trade: {e}")
                # exchange.create_market_buy_order(config.TRADING_SYMBOL, 1) # Example
            elif signal == 'sell' and trading_metrics.current_position == 'long':
                logging.info("EXECUTION: Placing PAPER SELL order. Closing LONG position.")
                profit_loss = trading_metrics.close_position(current_price)
                # Save trade to database
                try:
                    db_service.save_trade(
                        symbol=config.TRADING_SYMBOL,
                        side='sell',
                        price=current_price,
                        quantity=1.0,  # Fixed quantity for demo
                        strategy='SMA Crossover',
                        profit_loss=profit_loss
                    )
                except Exception as e:
                    logging.error(f"Failed to save trade: {e}")
                # exchange.create_market_sell_order(config.TRADING_SYMBOL, 1) # Example
            else:
                logging.info(f"No action taken. Current position: {trading_metrics.current_position}, Signal: {signal}")

            # Wait for the next candle
            logging.info(f"Waiting for the next {config.TIMEFRAME} candle...")
            time.sleep(timeframe_to_seconds(config.TIMEFRAME))

        except Exception as e:
            logging.error(f"An error occurred in the main loop: {e}")
            time.sleep(timeframe_to_seconds(config.TIMEFRAME))


if __name__ == "__main__":
    try:
        run_bot()
    except KeyboardInterrupt:
        logging.info("Bot stopped by user.")
        # Note: trading_metrics is not in scope here, so summary not available
        logging.info("Run summary not available due to scope.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")


if __name__ == "__main__":
    run_bot()

