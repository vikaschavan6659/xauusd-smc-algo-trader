from app.strategy.models.trade_signal import TradeSignal
from app.database.repository.trade_signal_repository import TradeSignalRepository


class SignalService:
    """
    Handles all operations related to Trade Signals.
    """

    @staticmethod
    def save(signal: TradeSignal):
        """
        Save incoming signal into database.

        Parameters:
            signal (TradeSignal)

        Returns:
            TradeSignalEntity
        """

        if signal is None:
            raise Exception("Trade Signal cannot be None")

        entity = TradeSignalRepository.save(signal)

        print("=" * 60)
        print("SIGNAL SAVED")
        print("=" * 60)
        print(f"ID         : {entity.id}")
        print(f"Symbol     : {entity.symbol}")
        print(f"Direction  : {entity.direction}")
        print(f"Entry      : {entity.entry_price}")
        print(f"SL         : {entity.stop_loss}")
        print(f"TP         : {entity.take_profit}")
        print(f"Status     : {entity.status}")
        print("=" * 60)

        return entity