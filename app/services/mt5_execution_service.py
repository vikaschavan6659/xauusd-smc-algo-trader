from typing import List

from app.mt5.orders import OrderService as MT5OrderService
from app.mt5.models.order_request import OrderRequest
from app.mt5.models.order_result import OrderResult


class MT5ExecutionService:
    """
    Executes pending orders in MT5.
    """

    @staticmethod
    def place_orders(order_requests: List[OrderRequest]) -> List[OrderResult]:

        results = []

        print("=" * 60)
        print("MT5 EXECUTION")
        print("=" * 60)

        for order in order_requests:

            print()
            print(f"Placing {order.direction} {order.symbol}")
            print(f"Entry : {order.entry_price}")

            result = MT5OrderService.place_pending_order(order)

            print(f"Success : {result.success}")
            print(f"Retcode : {result.retcode}")
            print(f"Order   : {result.order}")
            print(f"Comment : {result.comment}")

            results.append(result)

        print()
        print("=" * 60)
        print("MT5 EXECUTION FINISHED")
        print("=" * 60)

        return results