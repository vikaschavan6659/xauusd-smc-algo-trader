import MetaTrader5 as mt5
from app.config.settings import Settings


class MT5Connection:

    @staticmethod
    def initialize():

        print("=" * 50)
        print("Connecting to MT5...")
        print("=" * 50)

        print(f"MT5 Path   : {Settings.MT5_PATH}")
        print(f"Login      : {Settings.MT5_LOGIN}")
        print(f"Server     : {Settings.MT5_SERVER}")

        if not mt5.initialize(path=Settings.MT5_PATH):
            print("Initialize Error:", mt5.last_error())
            return False

        authorized = mt5.login(
            login=Settings.MT5_LOGIN,
            password=Settings.MT5_PASSWORD,
            server=Settings.MT5_SERVER
        )

        if not authorized:
            print("Login Error:", mt5.last_error())
            mt5.shutdown()
            return False

        print("✅ Connected Successfully")
        return True