from dataclasses import dataclass


@dataclass
class OrderResult:
    success: bool
    retcode: int
    order: int
    deal: int
    comment: str