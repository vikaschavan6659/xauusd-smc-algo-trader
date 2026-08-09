from app.strategy.models.order_block_result import OrderBlockResult


class OrderBlockCalculator:

    BUFFER = 500
    RR = 5

    @staticmethod
    def get_middle(high: float, low: float) -> float:
        return (high + low) / 2

    @staticmethod
    def get_buffer(point: float, buffer_points: int) -> float:
        return point * buffer_points

    @staticmethod
    def calculate(direction, ob_high, ob_low):

        middle = OrderBlockCalculator.get_middle(
            ob_high,
            ob_low
        )

        buffer = OrderBlockCalculator.get_buffer(
            0.001,
            OrderBlockCalculator.BUFFER
        )

        if direction == "BUY":

            edge = ob_high

            sl = ob_low - buffer

            risk = edge - sl

            tp = edge + (risk * OrderBlockCalculator.RR)

        else:

            edge = ob_low

            sl = ob_high + buffer

            risk = sl - edge

            tp = edge - (risk * OrderBlockCalculator.RR)

        return OrderBlockResult(
            primary_entry=round(edge, 3),
            runner_entry=round(middle, 3),
            stop_loss=round(sl, 3),
            take_profit=round(tp, 3)
        )