from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from app.database.database import Base


class TradeSignalEntity(Base):

    __tablename__ = "trade_signal"

    id = Column(Integer, primary_key=True, autoincrement=True)

    symbol = Column(String(20), nullable=False)

    direction = Column(String(10), nullable=False)

    ob_high = Column(Float, nullable=False)

    ob_low = Column(Float, nullable=False)

    entry_price = Column(Float, nullable=False)

    stop_loss = Column(Float, nullable=False)

    take_profit = Column(Float, nullable=False)

    status = Column(String(20), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)