import MetaTrader5 as mt5


class SymbolService:

    @staticmethod
    def get_symbol_info(symbol: str):

        symbol_info = mt5.symbol_info(symbol)

        if symbol_info is None:
            raise Exception(f"{symbol} not found.")

        if not symbol_info.visible:
            if not mt5.symbol_select(symbol, True):
                raise Exception(f"Unable to enable {symbol}")

        return {
            "name": symbol_info.name,
            "digits": symbol_info.digits,
            "point": symbol_info.point,
            "spread": symbol_info.spread,
            "trade_stops_level": symbol_info.trade_stops_level,
            "volume_min": symbol_info.volume_min,
            "volume_max": symbol_info.volume_max,
            "volume_step": symbol_info.volume_step
        }