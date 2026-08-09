import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
    
from app.strategy.calculator.order_block_calculator import OrderBlockCalculator


print("BUY")

buy = OrderBlockCalculator.calculate(
    direction="BUY",
    ob_high=4050.0,
    ob_low=4048.0
)

print(buy)

print()

print("SELL")

sell = OrderBlockCalculator.calculate(
    direction="SELL",
    ob_high=4050.0,
    ob_low=4048.0
)

print(sell)