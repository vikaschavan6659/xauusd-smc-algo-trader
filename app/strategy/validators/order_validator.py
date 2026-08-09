from app.strategy.models.trade_signal import TradeSignal
from app.config.settings import Settings


class OrderValidator:

    @staticmethod
    def validate(signal: TradeSignal):

        if signal.symbol != Settings.SYMBOL:
            raise Exception(
                f"Invalid Symbol : {signal.symbol}"
            )

        if signal.direction not in ["BUY", "SELL"]:
            raise Exception(
                f"Invalid Direction : {signal.direction}"
            )

        if signal.entry <= 0:
            raise Exception("Entry price must be greater than zero.")

        if signal.sl <= 0:
            raise Exception("Stop Loss must be greater than zero.")

        if signal.tp <= 0:
            raise Exception("Take Profit must be greater than zero.")

        return True