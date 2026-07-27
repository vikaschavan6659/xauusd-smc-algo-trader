from dataclasses import dataclass
from typing import Optional


@dataclass
class TradeOrder:
    order_name: str          # EDGE / MIDDLE
    symbol: str
    direction: str
    entry_price: float
    stop_loss: float
    take_profit: Optional[float]
    lot_size: float