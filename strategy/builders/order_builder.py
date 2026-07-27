from strategy.models.trade_order import TradeOrder
from strategy.models.order_block_model import OrderBlockModel
from strategy.calculator.order_block_calculator import OrderBlockCalculator

from config.settings import Settings
from core.enums import Direction, OrderRole


class OrderBuilder:

    @staticmethod
    def build(order_block: OrderBlockModel, point: float):

        middle = OrderBlockCalculator.get_middle(
            order_block.high,
            order_block.low
        )

        buffer = OrderBlockCalculator.get_buffer(
            point,
            Settings.SL_BUFFER_POINTS
        )

        orders = []

        if order_block.direction == Direction.BUY.value:

            edge_entry = order_block.high
            runner_entry = middle

            stop_loss = order_block.low - buffer

            risk = edge_entry - stop_loss

            take_profit = edge_entry + (risk * Settings.PRIMARY_RR)

        else:

            edge_entry = order_block.low
            runner_entry = middle

            stop_loss = order_block.high + buffer

            risk = stop_loss - edge_entry

            take_profit = edge_entry - (risk * Settings.PRIMARY_RR)

        # PRIMARY ORDER
        orders.append(
            TradeOrder(
                order_name=OrderRole.PRIMARY.value,
                symbol=order_block.symbol,
                direction=order_block.direction,
                entry_price=round(edge_entry, 3),
                stop_loss=round(stop_loss, 3),
                take_profit=round(take_profit, 3),
                lot_size=Settings.PRIMARY_LOT_SIZE
            )
        )

        # RUNNER ORDER
        orders.append(
            TradeOrder(
                order_name=OrderRole.RUNNER.value,
                symbol=order_block.symbol,
                direction=order_block.direction,
                entry_price=round(runner_entry, 3),
                stop_loss=round(stop_loss, 3),
                take_profit=None,
                lot_size=Settings.RUNNER_LOT_SIZE
            )
        )

        return orders