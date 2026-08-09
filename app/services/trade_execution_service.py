from app.services.signal_service import SignalService
from app.services.order_service import OrderService
from app.services.mt5_execution_service import MT5ExecutionService

from app.services.models.trade_execution_result import TradeExecutionResult

from app.database.repository.trade_order_repository import TradeOrderRepository
from app.core.mapper.order_request_mapper import OrderRequestMapper


class TradeExecutionService:

    @staticmethod
    def execute(signal):

        result = TradeExecutionResult()

        try:

            print("=" * 70)
            print("STARTING TRADE EXECUTION")
            print("=" * 70)

            #################################################
            # STEP 1
            # SAVE TRADE SIGNAL
            #################################################

            signal_entity = SignalService.save(signal)

            result.signal_id = signal_entity.id

            #################################################
            # STEP 2
            # BUILD PRIMARY + RUNNER ORDERS
            #################################################

            trade_orders = OrderService.build_orders(signal)

            result.orders = trade_orders

            #################################################
            # STEP 3
            # SAVE ORDERS
            #################################################

            print()
            print("=" * 70)
            print("SAVING ORDERS")
            print("=" * 70)

            saved_orders = []

            for order in trade_orders:

                entity = TradeOrderRepository.save(
                    signal_entity.id,
                    order
                )

                saved_orders.append(entity)

                print(
                    f"Saved : {entity.id} | "
                    f"{entity.order_name}"
                )

            #################################################
            # STEP 4
            # CONVERT ORDERS TO MT5 REQUESTS
            #################################################

            print()
            print("=" * 70)
            print("CONVERTING TO MT5 REQUEST")
            print("=" * 70)

            mt5_requests = []

            for order in trade_orders:

                mt5_request = OrderRequestMapper.to_mt5_request(
                    order
                )

                mt5_requests.append(mt5_request)

            #################################################
            # STEP 5
            # EXECUTE ORDERS IN MT5
            #################################################

            mt5_results = MT5ExecutionService.place_orders(
                mt5_requests
            )

            result.mt5_results = mt5_results

            #################################################
            # STEP 6
            # UPDATE ORDER STATUS
            #################################################

            print()
            print("=" * 70)
            print("UPDATING DATABASE")
            print("=" * 70)

            for entity, mt5 in zip(
                saved_orders,
                mt5_results
            ):

                if mt5.success:

                    TradeOrderRepository.update_mt5_order(
                        entity.id,
                        mt5.order
                    )

                    TradeOrderRepository.update_status(
                        entity.id,
                        "PLACED"
                    )

                    print(
                        f"Order {entity.id} -> PLACED"
                    )

                else:

                    TradeOrderRepository.update_status(
                        entity.id,
                        "FAILED"
                    )

                    print(
                        f"Order {entity.id} -> FAILED"
                    )

                    result.add_error(
                        mt5.comment
                    )

            #################################################
            # FINAL RESULT
            #################################################

            result.success = not result.has_errors

            print()
            print("=" * 70)
            print("TRADE EXECUTION FINISHED")
            print("=" * 70)

            return result

        except Exception as ex:

            result.add_error(str(ex))

            result.success = False

            return result
