from dataclasses import dataclass


@dataclass
class TradeSignal:

    symbol: str
    direction: str

    entry: float
    sl: float
    tp: float

    ob_high: float
    ob_low: float
