from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from datetime import datetime

# Database URL - usando SQLite para simplicidad, fácilmente cambiable a PostgreSQL/MySQL
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///trading_bot.db")

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class Trade(Base):
    """Modelo para almacenar trades ejecutados"""
    __tablename__ = "trades"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    symbol = Column(String(20), nullable=False)
    side = Column(String(10), nullable=False)  # 'buy' or 'sell'
    price = Column(Float, nullable=False)
    quantity = Column(Float, nullable=False)
    strategy = Column(String(50), nullable=False)
    profit_loss = Column(Float, default=0.0)
    status = Column(String(20), default='executed')  # 'executed', 'pending', 'cancelled'
    exchange_order_id = Column(String(100))
    notes = Column(Text)

class MarketData(Base):
    """Modelo para almacenar datos históricos de mercado"""
    __tablename__ = "market_data"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, nullable=False, index=True)
    symbol = Column(String(20), nullable=False, index=True)
    timeframe = Column(String(10), nullable=False)
    open_price = Column(Float, nullable=False)
    high_price = Column(Float, nullable=False)
    low_price = Column(Float, nullable=False)
    close_price = Column(Float, nullable=False)
    volume = Column(Float, nullable=False)
    sma_short = Column(Float)
    sma_long = Column(Float)

class BotMetrics(Base):
    """Modelo para almacenar métricas históricas del bot"""
    __tablename__ = "bot_metrics"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    total_trades = Column(Integer, default=0)
    winning_trades = Column(Integer, default=0)
    losing_trades = Column(Integer, default=0)
    total_profit = Column(Float, default=0.0)
    win_rate = Column(Float, default=0.0)
    current_position = Column(String(10))  # 'long', 'short', None
    current_price = Column(Float)

class BotConfig(Base):
    """Modelo para almacenar configuraciones del bot"""
    __tablename__ = "bot_config"

    id = Column(Integer, primary_key=True, index=True)
    key = Column(String(100), unique=True, nullable=False)
    value = Column(String(500))
    value_type = Column(String(20), default='string')  # 'string', 'int', 'float', 'bool'
    description = Column(Text)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class BotLog(Base):
    """Modelo para almacenar logs del bot"""
    __tablename__ = "bot_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    level = Column(String(10), nullable=False)  # 'DEBUG', 'INFO', 'WARNING', 'ERROR'
    message = Column(Text, nullable=False)
    module = Column(String(50))
    function = Column(String(50))

def get_db():
    """Dependency para obtener sesión de base de datos"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_database():
    """Inicializar base de datos y crear tablas"""
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully")

if __name__ == "__main__":
    init_database()