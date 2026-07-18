from dataclasses import dataclass


@dataclass
class SymbolInfo:
    name: str
    digits: int
    point: float
    spread: int
    trade_stops_level: int
    volume_min: float
    volume_max: float
    volume_step: float