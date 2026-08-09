from app.mt5.models.order_request import OrderRequest


class OrderRequestMapper:

    @staticmethod
    def to_mt5_request(trade_order):

        return OrderRequest(
            symbol=trade_order.symbol,
            direction=trade_order.direction,
            volume=trade_order.lot_size,
            entry_price=trade_order.entry_price,
            stop_loss=trade_order.stop_loss,
            take_profit=trade_order.take_profit
        )