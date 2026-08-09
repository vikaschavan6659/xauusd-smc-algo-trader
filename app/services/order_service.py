from app.strategy.builders.order_builder import OrderBuilder
from app.strategy.models.order_block_model import OrderBlockModel
from app.strategy.models.trade_signal import TradeSignal

from app.mt5.symbol import SymbolService

import MetaTrader5 as mt5


class OrderService:
    """
    Responsible for generating PRIMARY and RUNNER
    orders from an Order Block.
    """

    @staticmethod
    def build_orders(signal: TradeSignal):

        if signal is None:
            raise Exception("TradeSignal cannot be None")

        # Check MT5 connection
        terminal = mt5.terminal_info()

        if terminal is None:
            raise Exception(
                "MT5 is not connected. Initialize MT5 before processing orders."
            )

        # Get MT5 symbol information
        symbol_info = SymbolService.get_symbol_info(
            signal.symbol
        )

        point = symbol_info["point"]

        # Convert TradeSignal -> OrderBlockModel
        order_block = OrderBlockModel(
            symbol=signal.symbol,
            direction=signal.direction,
            high=signal.ob_high,
            low=signal.ob_low
        )

        print()
        print("=" * 60)
        print("ORDER BLOCK")
        print("=" * 60)

        print(f"Symbol     : {order_block.symbol}")
        print(f"Direction  : {order_block.direction}")
        print(f"OB High    : {order_block.high}")
        print(f"OB Low     : {order_block.low}")
        print(f"Point      : {point}")

        # Build PRIMARY + RUNNER orders
        orders = OrderBuilder.build(
            order_block,
            point
        )

        print()
        print("=" * 60)
        print("ORDER BUILDER")
        print("=" * 60)

        print(f"Total Orders : {len(orders)}")
        print()

        for order in orders:

            print(f"Order Name : {order.order_name}")
            print(f"Symbol     : {order.symbol}")
            print(f"Direction  : {order.direction}")
            print(f"Entry      : {order.entry_price}")
            print(f"SL         : {order.stop_loss}")
            print(f"TP         : {order.take_profit}")
            print(f"Lot Size   : {order.lot_size}")
            print("-" * 40)

        return orders
