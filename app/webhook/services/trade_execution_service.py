from app.strategy.models.trade_signal import TradeSignal
from app.strategy.models.order_block_model import OrderBlockModel

from app.strategy.builders.order_builder import OrderBuilder

from app.database.repository.trade_signal_repository import TradeSignalRepository
from app.database.repository.trade_order_repository import TradeOrderRepository

from app.mt5.symbol import SymbolService
from app.mt5.orders import OrderService
from app.mt5.models.order_request import OrderRequest


class TradeExecutionService:

    @staticmethod
    def execute(data: dict):

        print("=" * 60)
        print("NEW TRADE SIGNAL")
        print("=" * 60)

        print(data)

        # Create Order Block
        order_block = OrderBlockModel(
            symbol=data["symbol"],
            direction=data["direction"],
            high=data["ob_high"],
            low=data["ob_low"]
        )

        # Build Orders
        orders = OrderBuilder.build(
            order_block,
            SymbolService.get_point(order_block.symbol)
        )

        # Temporary signal (until we redesign trade_signal)
        signal = TradeSignal(
            symbol=order_block.symbol,
            direction=order_block.direction,
            entry=orders[0].entry_price,
            sl=orders[0].stop_loss,
            tp=orders[0].take_profit
        )

        saved_signal = TradeSignalRepository.save(signal)

        print(f"Signal Saved : {saved_signal.id}")

        for order in orders:

            saved_order = TradeOrderRepository.save(
                saved_signal.id,
                order
            )

            print(f"Order Saved : {saved_order.id}")

            request = OrderRequest(
                symbol=order.symbol,
                direction=order.direction,
                volume=order.lot_size,
                entry_price=order.entry_price,
                stop_loss=order.stop_loss,
                take_profit=order.take_profit
            )

            result = OrderService.place_pending_order(request)

            print(result)