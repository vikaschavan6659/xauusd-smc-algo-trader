import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.services.order_service import OrderService
from app.strategy.models.trade_signal import TradeSignal


signal = TradeSignal(
    symbol="XAUUSDm",
    direction="BUY",
    entry=4050.0,
    sl=4047.8,
    tp=4056.6
)

orders = OrderService.build_orders(signal)

print()
print("Generated Orders :", len(orders))