from dataclasses import dataclass


@dataclass
class OrderResult:
    success: bool
    ticket: int
    message: str