from dataclasses import dataclass


@dataclass
class OrderBlockModel:
    high: float
    low: float
    middle: float
    direction: str