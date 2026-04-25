import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, Integer, DateTime, JSON
from sqlalchemy.dialects.postgresql import UUID, TIMESTAMP
from app.core.db import Base
class MarketData(Base):
    __tablename__ = "market_data"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String, index=True, nullable=False)
    timeframe = Column(String, nullable=False)
    timestamp = Column(TIMESTAMP(timezone=True), index=True, nullable=False)
    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    volume = Column(Float)
    oi = Column(Float, nullable=True)
class Trade(Base):
    __tablename__ = "trades"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String, index=True, nullable=False)
    side = Column(String, nullable=False)
    entry_price = Column(Float)
    quantity = Column(Integer)
    stop_loss = Column(Float)
    take_profit = Column(Float)
    exit_price = Column(Float, nullable=True)
    pnl = Column(Float, nullable=True)
    status = Column(String, default="OPEN")
    strategy = Column(String)
    risk_score = Column(Float)
    timestamp = Column(TIMESTAMP(timezone=True), default=datetime.utcnow)
    metadata = Column(JSON)
