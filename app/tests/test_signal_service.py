from app.services.signal_service import SignalService
from app.strategy.models.trade_signal import TradeSignal


signal = TradeSignal(
    symbol="XAUUSDm",
    direction="BUY",
    entry=4050.0,
    sl=4047.8,
    tp=4056.6
)

entity = SignalService.save(signal)

print()
print("Saved Signal ID :", entity.id)