from app.database.init_db import create_tables

from app.database.repository.trade_signal_repository import TradeSignalRepository
from app.database.repository.trade_order_repository import TradeOrderRepository

from app.strategy.models.trade_signal import TradeSignal
from app.strategy.models.order_block_model import OrderBlockModel
from app.strategy.builders.order_builder import OrderBuilder


def main():

    print("=" * 60)
    print("ORDER BUILDER TEST")
    print("=" * 60)

    # Create database tables
    create_tables()

    # ---------------------------------------------------
    # Dummy Order Block (later this comes from TradingView)
    # ---------------------------------------------------

    order_block = OrderBlockModel(
        symbol="XAUUSDm",
        direction="BUY",
        high=4050.000,
        low=4048.000
    )

    # ---------------------------------------------------
    # Build Orders
    # ---------------------------------------------------

    orders = OrderBuilder.build(
        order_block=order_block,
        point=0.001
    )

    print("\nGenerated Orders")
    print("-" * 60)

    for order in orders:
        print(order)

    # ---------------------------------------------------
    # Save Trade Signal
    # (Temporary until webhook is connected)
    # ---------------------------------------------------

    signal = TradeSignal(
        symbol="XAUUSDm",
        direction="BUY",
        entry=4050.000,
        sl=4047.800,
        tp=4056.600
    )

    saved_signal = TradeSignalRepository.save(signal)

    print("\nSignal Saved Successfully")
    print(f"Signal ID : {saved_signal.id}")

    # ---------------------------------------------------
    # Save Orders
    # ---------------------------------------------------

    print("\nSaving Orders")
    print("-" * 60)

    for order in orders:

        saved_order = TradeOrderRepository.save(
            saved_signal.id,
            order
        )

        print(
            f"Order ID : {saved_order.id} | "
            f"{saved_order.order_name} | "
            f"{saved_order.status}"
        )

    print("\nAll Orders Saved Successfully")


if __name__ == "__main__":
    main()