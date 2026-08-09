from dataclasses import dataclass, field
from typing import List


@dataclass
class TradeExecutionResult:

    success: bool = False

    signal_id: int | None = None

    orders: List = field(default_factory=list)

    mt5_results: List = field(default_factory=list)

    errors: List[str] = field(default_factory=list)

    def add_error(self, message: str):
        self.errors.append(message)

    @property
    def has_errors(self):
        return len(self.errors) > 0