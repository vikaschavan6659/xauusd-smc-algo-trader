from config.settings import Settings

from database.init_db import create_tables
from database.repository.trade_signal_repository import TradeSignalRepository

from mt5.connection import MT5Connection
from mt5.account import AccountService
from mt5.symbol import SymbolService
from mt5.orders import OrderService

from strategy.models.trade_signal import TradeSignal
from strategy.validators.order_validator import OrderValidator


def main():

    print("=" * 60)
    print("XAUUSD SMC ALGO TRADER")
    print("=" * 60)

    # Create database tables
    create_tables()

    # Connect MT5
    MT5Connection.initialize()

    # Account Information
    account = AccountService.get_account_info()

    print("\nACCOUNT INFORMATION")
    print("-" * 60)
    print(account)

    # Symbol Information
    symbol = SymbolService.get_symbol_info(Settings.SYMBOL)

    print("\nSYMBOL INFORMATION")
    print("-" * 60)
    print(symbol)

    # Dummy Trade Signal (later comes from TradingView)
    signal = TradeSignal(
        symbol=Settings.SYMBOL,
        direction="BUY",
        entry=64300.50,
        sl=64100.50,
        tp=65100.500
    )

    print("\nTRADE SIGNAL")
    print("-" * 60)
    print(signal)

    # Validate Signal
    OrderValidator.validate(signal)

    print("\n✅ Signal Validation Successful")

    # Save Signal into Database
    saved_signal = TradeSignalRepository.save(signal)

    print(f"\n✅ Signal Saved Successfully (ID : {saved_signal.id})")

    # Create MT5 Order Request
    order_request = OrderService.create_pending_order(signal)

    print("\nORDER REQUEST")
    print("-" * 60)
    print(order_request)

    # Send Pending Order to MT5
    order_result = OrderService.place_pending_order(order_request)

    print("\nORDER RESULT")
    print("-" * 60)
    print(order_result)


if __name__ == "__main__":
    main()