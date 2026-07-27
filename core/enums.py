from enum import Enum


class Direction(Enum):
    BUY = "BUY"
    SELL = "SELL"


class OrderRole(Enum):
    PRIMARY = "PRIMARY"
    RUNNER = "RUNNER"


class OrderStatus(Enum):
    PENDING = "PENDING"
    PLACED = "PLACED"
    FILLED = "FILLED"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"