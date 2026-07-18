import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    MT5_PATH = os.getenv("MT5_PATH")
    SYMBOL = os.getenv("SYMBOL")
    MT5_LOGIN = int(os.getenv("MT5_LOGIN"))
    MT5_PASSWORD = os.getenv("MT5_PASSWORD")
    MT5_SERVER = os.getenv("MT5_SERVER")