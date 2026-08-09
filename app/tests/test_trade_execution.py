from app.services.trade_execution_service import TradeExecutionService
from app.strategy.models.trade_signal import TradeSignal


signal = TradeSignal(
    symbol="BTCUSDm",
    direction="BUY",
    entry=112000,
    sl=111800,
    tp=112600
)

result = TradeExecutionService.execute(signal)

print()

print(result.success)

print(result.signal_id)

print(result.errors)