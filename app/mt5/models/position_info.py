from dataclasses import dataclass


@dataclass
class PositionInfo:
    ticket: int
    symbol: str
    volume: float
    open_price: float
    stop_loss: float
    take_profit: float
    profit: float