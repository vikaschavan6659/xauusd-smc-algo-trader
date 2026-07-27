from dataclasses import dataclass


@dataclass
class OrderBlockModel:
    symbol: str
    direction: str
    high: float
    low: float