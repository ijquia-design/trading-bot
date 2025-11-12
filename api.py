from flask import Flask, jsonify, request
from flask_cors import CORS
from models.bot_state import BotState
from models.db_service import db_service
import threading

app = Flask(__name__)
CORS(app)  # Enable CORS for frontend

# Shared bot state
bot_state = BotState()

@app.route('/api/status', methods=['GET'])
def get_status():
    return jsonify({
        'is_running': bot_state.is_running,
        'message': 'Bot is running' if bot_state.is_running else 'Bot is stopped'
    })

@app.route('/api/metrics', methods=['GET'])
def get_metrics():
    metrics = bot_state.get_metrics()
    return jsonify(metrics)

@app.route('/api/chart', methods=['GET'])
def get_chart():
    data = bot_state.get_data()
    if data is not None:
        # Convert DataFrame to dict for JSON
        chart_data = {
            'timestamps': data['timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S').tolist(),
            'open': data['open'].tolist(),
            'high': data['high'].tolist(),
            'low': data['low'].tolist(),
            'close': data['close'].tolist(),
            'volume': data['volume'].tolist(),
            'sma_short': data.get('sma_short', []).tolist() if 'sma_short' in data else [],
            'sma_long': data.get('sma_long', []).tolist() if 'sma_long' in data else []
        }
        return jsonify(chart_data)
    else:
        return jsonify({'error': 'No data available'}), 404

@app.route('/api/config', methods=['GET'])
def get_config():
    # Return current config (simplified)
    return jsonify({
        'trading_symbol': bot_state.config.TRADING_SYMBOL if bot_state.config else 'BTC/USDT',
        'timeframe': bot_state.config.TIMEFRAME if bot_state.config else '1m',
        'sma_short_period': bot_state.config.SMA_SHORT_PERIOD if bot_state.config else 10,
        'sma_long_period': bot_state.config.SMA_LONG_PERIOD if bot_state.config else 30
    })

@app.route('/api/trades', methods=['GET'])
def get_trades():
    """Obtener historial de trades"""
    limit = int(request.args.get('limit', 50))
    symbol = request.args.get('symbol')
    try:
        trades = db_service.get_trades(limit=limit, symbol=symbol)
        return jsonify([{
            'id': t.id,
            'timestamp': t.timestamp.isoformat(),
            'symbol': t.symbol,
            'side': t.side,
            'price': t.price,
            'quantity': t.quantity,
            'strategy': t.strategy,
            'profit_loss': t.profit_loss,
            'status': t.status
        } for t in trades])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/market-data', methods=['GET'])
def get_market_data():
    """Obtener datos históricos de mercado"""
    symbol = request.args.get('symbol', 'BTC/USDT')
    timeframe = request.args.get('timeframe', '1m')
    limit = int(request.args.get('limit', 1000))
    try:
        market_data = db_service.get_market_data(symbol, timeframe, limit)
        return jsonify([{
            'timestamp': m.timestamp.isoformat(),
            'symbol': m.symbol,
            'timeframe': m.timeframe,
            'open': m.open_price,
            'high': m.high_price,
            'low': m.low_price,
            'close': m.close_price,
            'volume': m.volume,
            'sma_short': m.sma_short,
            'sma_long': m.sma_long
        } for m in market_data])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    """Obtener estadísticas de trading"""
    days = int(request.args.get('days', 30))
    try:
        stats = db_service.get_trade_statistics(days=days)
        return jsonify(stats)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/metrics-history', methods=['GET'])
def get_metrics_history():
    """Obtener historial de métricas"""
    days = int(request.args.get('days', 7))
    try:
        metrics_history = db_service.get_metrics_history(days=days)
        return jsonify([{
            'timestamp': m.timestamp.isoformat(),
            'total_trades': m.total_trades,
            'winning_trades': m.winning_trades,
            'losing_trades': m.losing_trades,
            'total_profit': m.total_profit,
            'win_rate': m.win_rate,
            'current_position': m.current_position,
            'current_price': m.current_price
        } for m in metrics_history])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def run_api():
    app.run(host='0.0.0.0', port=5000, debug=False, use_reloader=False)

def start_api_thread():
    api_thread = threading.Thread(target=run_api, daemon=True)
    api_thread.start()
    print("API server started on http://localhost:5000")

if __name__ == '__main__':
    run_api()