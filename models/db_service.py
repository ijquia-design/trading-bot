from sqlalchemy.orm import Session
from .database import Trade, MarketData, BotMetrics, BotConfig, BotLog, SessionLocal
from datetime import datetime, timedelta
from typing import List, Optional

class DatabaseService:
    """Servicio para operaciones de base de datos"""

    def __init__(self):
        self.db = SessionLocal()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.db.close()

    # Trade operations
    def save_trade(self, symbol: str, side: str, price: float, quantity: float,
                   strategy: str, profit_loss: float = 0.0, exchange_order_id: str = None) -> Trade:
        """Guardar un trade ejecutado"""
        trade = Trade(
            symbol=symbol,
            side=side,
            price=price,
            quantity=quantity,
            strategy=strategy,
            profit_loss=profit_loss,
            exchange_order_id=exchange_order_id
        )
        self.db.add(trade)
        self.db.commit()
        self.db.refresh(trade)
        return trade

    def get_trades(self, limit: int = 100, symbol: str = None) -> List[Trade]:
        """Obtener trades recientes"""
        query = self.db.query(Trade).order_by(Trade.timestamp.desc())
        if symbol:
            query = query.filter(Trade.symbol == symbol)
        return query.limit(limit).all()

    def get_trades_by_date_range(self, start_date: datetime, end_date: datetime) -> List[Trade]:
        """Obtener trades en un rango de fechas"""
        return self.db.query(Trade).filter(
            Trade.timestamp.between(start_date, end_date)
        ).order_by(Trade.timestamp).all()

    # Market data operations
    def save_market_data(self, symbol: str, timeframe: str, data_df):
        """Guardar datos de mercado históricos"""
        for _, row in data_df.iterrows():
            market_data = MarketData(
                timestamp=row['timestamp'],
                symbol=symbol,
                timeframe=timeframe,
                open_price=row['open'],
                high_price=row['high'],
                low_price=row['low'],
                close_price=row['close'],
                volume=row['volume'],
                sma_short=row.get('sma_short'),
                sma_long=row.get('sma_long')
            )
            self.db.add(market_data)
        self.db.commit()

    def get_market_data(self, symbol: str, timeframe: str, limit: int = 1000) -> List[MarketData]:
        """Obtener datos de mercado históricos"""
        return self.db.query(MarketData).filter(
            MarketData.symbol == symbol,
            MarketData.timeframe == timeframe
        ).order_by(MarketData.timestamp.desc()).limit(limit).all()

    # Metrics operations
    def save_metrics(self, metrics_data: dict):
        """Guardar métricas del bot"""
        metrics = BotMetrics(**metrics_data)
        self.db.add(metrics)
        self.db.commit()
        self.db.refresh(metrics)
        return metrics

    def get_latest_metrics(self) -> Optional[BotMetrics]:
        """Obtener las métricas más recientes"""
        return self.db.query(BotMetrics).order_by(BotMetrics.timestamp.desc()).first()

    def get_metrics_history(self, days: int = 30) -> List[BotMetrics]:
        """Obtener historial de métricas"""
        start_date = datetime.utcnow() - timedelta(days=days)
        return self.db.query(BotMetrics).filter(
            BotMetrics.timestamp >= start_date
        ).order_by(BotMetrics.timestamp).all()

    # Configuration operations
    def save_config(self, key: str, value: str, value_type: str = 'string', description: str = ''):
        """Guardar configuración"""
        config = self.db.query(BotConfig).filter(BotConfig.key == key).first()
        if config:
            config.value = value
            config.value_type = value_type
            config.description = description
        else:
            config = BotConfig(key=key, value=value, value_type=value_type, description=description)
            self.db.add(config)
        self.db.commit()
        return config

    def get_config(self, key: str) -> Optional[BotConfig]:
        """Obtener configuración por clave"""
        return self.db.query(BotConfig).filter(BotConfig.key == key).first()

    def get_all_config(self) -> List[BotConfig]:
        """Obtener toda la configuración"""
        return self.db.query(BotConfig).all()

    # Logging operations
    def save_log(self, level: str, message: str, module: str = '', function: str = ''):
        """Guardar log del bot"""
        log_entry = BotLog(level=level, message=message, module=module, function=function)
        self.db.add(log_entry)
        self.db.commit()
        return log_entry

    def get_logs(self, level: str = None, limit: int = 100) -> List[BotLog]:
        """Obtener logs del bot"""
        query = self.db.query(BotLog).order_by(BotLog.timestamp.desc())
        if level:
            query = query.filter(BotLog.level == level)
        return query.limit(limit).all()

    # Analytics methods
    def get_trade_statistics(self, days: int = 30):
        """Obtener estadísticas de trading"""
        start_date = datetime.utcnow() - timedelta(days=days)
        trades = self.db.query(Trade).filter(Trade.timestamp >= start_date).all()

        if not trades:
            return {
                'total_trades': 0,
                'winning_trades': 0,
                'losing_trades': 0,
                'win_rate': 0.0,
                'total_profit': 0.0,
                'avg_profit_per_trade': 0.0
            }

        winning_trades = [t for t in trades if t.profit_loss > 0]
        total_profit = sum(t.profit_loss for t in trades)

        return {
            'total_trades': len(trades),
            'winning_trades': len(winning_trades),
            'losing_trades': len(trades) - len(winning_trades),
            'win_rate': len(winning_trades) / len(trades) * 100,
            'total_profit': total_profit,
            'avg_profit_per_trade': total_profit / len(trades)
        }

# Instancia global del servicio
db_service = DatabaseService()