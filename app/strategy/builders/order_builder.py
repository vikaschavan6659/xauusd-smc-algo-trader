from app.strategy.models.trade_order import TradeOrder
from app.strategy.models.order_block_model import OrderBlockModel
from app.strategy.calculator.order_block_calculator import OrderBlockCalculator

from app.config.settings import Settings
from app.core.enums import Direction, OrderRole


class OrderBuilder:

    @staticmethod
    def build(order_block: OrderBlockModel, point: float):

        # Middle Entry
        middle = OrderBlockCalculator.get_middle(
            order_block.high,
            order_block.low
        )

        # SL Buffer
        buffer = OrderBlockCalculator.get_buffer(
            point,
            Settings.SL_BUFFER_POINTS
        )

        orders = []

        ##################################################
        # BUY ORDER
        ##################################################

        if order_block.direction == Direction.BUY.value:

            edge_entry = order_block.high
            runner_entry = middle

            stop_loss = order_block.low - buffer

            risk = edge_entry - stop_loss

            # PRIMARY TP (Risk Reward)
            primary_tp = edge_entry + (
                risk * Settings.PRIMARY_RR
            )

            # RUNNER TP (Fixed Target)
            runner_tp = edge_entry + (
                point * Settings.RUNNER_TARGET_POINTS
            )

        ##################################################
        # SELL ORDER
        ##################################################

        else:

            edge_entry = order_block.low
            runner_entry = middle

            stop_loss = order_block.high + buffer

            risk = stop_loss - edge_entry

            # PRIMARY TP (Risk Reward)
            primary_tp = edge_entry - (
                risk * Settings.PRIMARY_RR
            )

            # RUNNER TP (Fixed Target)
            runner_tp = edge_entry - (
                point * Settings.RUNNER_TARGET_POINTS
            )

        ##################################################
        # PRIMARY ORDER
        ##################################################

        orders.append(

            TradeOrder(
                order_name=OrderRole.PRIMARY.value,
                symbol=order_block.symbol,
                direction=order_block.direction,
                entry_price=round(edge_entry, 3),
                stop_loss=round(stop_loss, 3),
                take_profit=round(primary_tp, 3),
                lot_size=Settings.PRIMARY_LOT_SIZE
            )

        )

        ##################################################
        # RUNNER ORDER
        ##################################################

        orders.append(

            TradeOrder(
                order_name=OrderRole.RUNNER.value,
                symbol=order_block.symbol,
                direction=order_block.direction,
                entry_price=round(runner_entry, 3),
                stop_loss=round(stop_loss, 3),
                take_profit=round(runner_tp, 3),
                lot_size=Settings.RUNNER_LOT_SIZE
            )

        )

        return orders