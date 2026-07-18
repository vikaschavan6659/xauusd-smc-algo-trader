from config.settings import Settings
from mt5.connection import MT5Connection
from mt5.account import AccountService
from mt5.symbol import SymbolService


def main():

    MT5Connection.initialize()

    AccountService.get_account_info()

    symbol = SymbolService.get_symbol_info(Settings.SYMBOL)

    print("=" * 50)
    print("Symbol Information")
    print("=" * 50)

    for key, value in symbol.items():
        print(f"{key:<20}: {value}")


if __name__ == "__main__":
    main()