from dataclasses import dataclass


@dataclass
class OrderBlockResult:

    primary_entry: float

    runner_entry: float

    stop_loss: float

    take_profit: float