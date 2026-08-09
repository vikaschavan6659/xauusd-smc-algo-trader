from app.mt5.symbol import SymbolService


class SymbolMapper:
    """
    Maps TradingView symbols to broker/MT5 symbols.
    """

    SYMBOL_MAP = {
        "XAUUSD": "XAUUSDm",
        "BTCUSD": "BTCUSDm",
        "EURUSD": "EURUSDm",
        "GBPUSD": "GBPUSDm",
        "USDJPY": "USDJPYm",
        "AUDUSD": "AUDUSDm",
        "USDCAD": "USDCADm",
        "USDCHF": "USDCHFm",
        "NZDUSD": "NZDUSDm",
    }

    @staticmethod
    def to_mt5_symbol(tradingview_symbol: str) -> str:

        if not tradingview_symbol:
            raise Exception("TradingView symbol cannot be empty.")

        symbol = tradingview_symbol.upper().strip()

        mt5_symbol = SymbolMapper.SYMBOL_MAP.get(symbol)

        if mt5_symbol is None:
            raise Exception(
                f"No MT5 symbol mapping found for TradingView symbol: {symbol}"
            )

        return mt5_symbol

    @staticmethod
    def validate_mt5_symbol(mt5_symbol: str):

        # This uses the same SymbolService you already tested.
        return SymbolService.get_symbol_info(mt5_symbol)