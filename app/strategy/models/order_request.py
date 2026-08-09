from dataclasses import dataclass
from typing import Optional


@dataclass
class OrderRequest:

    order_name: str        # EDGE or MIDDLE

    symbol: str

    direction: str

    volume: float

    entry_price: float

    stop_loss: float

    take_profit: Optional[float]