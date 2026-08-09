from dataclasses import dataclass


@dataclass
class OrderRequest:
    symbol: str
    direction: str
    volume: float
    entry_price: float
    stop_loss: float
    take_profit: float