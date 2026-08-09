from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from datetime import datetime

from app.database.database import Base


class TradeOrderEntity(Base):

    __tablename__ = "trade_order"

    id = Column(Integer, primary_key=True, autoincrement=True)

    signal_id = Column(Integer, ForeignKey("trade_signal.id"))

    order_name = Column(String(20), nullable=False)

    symbol = Column(String(20), nullable=False)

    direction = Column(String(10), nullable=False)

    entry_price = Column(Float, nullable=False)

    stop_loss = Column(Float, nullable=False)

    take_profit = Column(Float)

    lot_size = Column(Float, nullable=False)

    status = Column(String(20), nullable=False)

    mt5_order_id = Column(String(50))

    created_at = Column(DateTime, default=datetime.utcnow)