from app.strategy.models.trade_signal import TradeSignal
from app.strategy.calculator.order_block_calculator import OrderBlockCalculator
from app.mt5.symbol_mapper import SymbolMapper


class SignalFactory:

    @staticmethod
    def create(payload):

        tradingview_symbol = payload["symbol"]

        mt5_symbol = SymbolMapper.to_mt5_symbol(
            tradingview_symbol
        )

        ob_high = float(payload["ob_high"])
        ob_low = float(payload["ob_low"])

        result = OrderBlockCalculator.calculate(
            direction=payload["direction"],
            ob_high=ob_high,
            ob_low=ob_low
        )

        return TradeSignal(
            symbol=mt5_symbol,
            direction=payload["direction"],
            entry=result.primary_entry,
            sl=result.stop_loss,
            tp=result.take_profit,
            ob_high=ob_high,
            ob_low=ob_low
        )
