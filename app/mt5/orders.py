import MetaTrader5 as mt5

from app.core.enums import Direction
from app.mt5.models.order_request import OrderRequest
from app.mt5.models.order_result import OrderResult
from app.config.settings import Settings
from app.strategy.models.trade_signal import TradeSignal


class OrderService:

    MAGIC_NUMBER = Settings.MAGIC_NUMBER

    @staticmethod
    def create_pending_order(signal: TradeSignal) -> OrderRequest:

        return OrderRequest(
            symbol=signal.symbol,
            direction=signal.direction,
            volume=Settings.DEFAULT_LOT_SIZE,
            entry_price=signal.entry,
            stop_loss=signal.sl,
            take_profit=signal.tp
        )

    @staticmethod
    def place_pending_order(order: OrderRequest) -> OrderResult:

        if order.direction == Direction.BUY.value:
            order_type = mt5.ORDER_TYPE_BUY_LIMIT
        else:
            order_type = mt5.ORDER_TYPE_SELL_LIMIT

        request = {
            "action": mt5.TRADE_ACTION_PENDING,
            "symbol": order.symbol,
            "volume": order.volume,
            "type": order_type,
            "price": order.entry_price,
            "sl": order.stop_loss,
            "tp": order.take_profit,
            "magic": OrderService.MAGIC_NUMBER,
            "comment": "XAUUSD Algo Bot",
            "type_time": mt5.ORDER_TIME_GTC,
            "type_filling": mt5.ORDER_FILLING_RETURN,
        }

        print("=" * 50)
        print("MT5 REQUEST")
        print("=" * 50)

        for key, value in request.items():
            print(f"{key:<15}: {value}")

        result = mt5.order_send(request)

        if result is None:
            raise Exception(mt5.last_error())

        print("\n" + "=" * 50)
        print("MT5 RESPONSE")
        print("=" * 50)

        for field in result._asdict():
            print(f"{field:<20}: {getattr(result, field)}")

        return OrderResult(
            success=result.retcode == mt5.TRADE_RETCODE_DONE,
            retcode=result.retcode,
            order=result.order,
            deal=result.deal,
            comment=result.comment
        )