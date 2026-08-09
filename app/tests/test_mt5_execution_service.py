import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.services.mt5_execution_service import MT5ExecutionService


from app.mt5.models.order_request import OrderRequest


order = OrderRequest(
    symbol="BTCUSDm",          # use BTC when Gold market is closed
    direction="BUY",
    volume=0.01,
    entry_price=112000,
    stop_loss=111500,
    take_profit=113500
)

results = MT5ExecutionService.place_orders([order])

print()
print(results)