import os
from dotenv import load_dotenv

load_dotenv()


class Settings:

    MT5_PATH = os.getenv("MT5_PATH")
    SYMBOL = os.getenv("SYMBOL")
    MT5_LOGIN = int(os.getenv("MT5_LOGIN"))
    MT5_PASSWORD = os.getenv("MT5_PASSWORD")
    MT5_SERVER = os.getenv("MT5_SERVER")
    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = int(os.getenv("DB_PORT"))
    DB_NAME = os.getenv("DB_NAME")
    DB_USERNAME = os.getenv("DB_USERNAME")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DEFAULT_LOT_SIZE = float(os.getenv("DEFAULT_LOT_SIZE"))
    MAGIC_NUMBER = int(os.getenv("MAGIC_NUMBER"))
    EDGE_LOT_SIZE = float(os.getenv("EDGE_LOT_SIZE"))
    MIDDLE_LOT_SIZE = float(os.getenv("MIDDLE_LOT_SIZE"))
    SL_BUFFER_POINTS = int(os.getenv("SL_BUFFER_POINTS"))
    EDGE_RR = float(os.getenv("EDGE_RR"))
    PRIMARY_LOT_SIZE = float(os.getenv("PRIMARY_LOT_SIZE"))
    RUNNER_LOT_SIZE = float(os.getenv("RUNNER_LOT_SIZE"))
    PRIMARY_RR = float(os.getenv("PRIMARY_RR"))
    RUNNER_TARGET_POINTS = int(os.getenv("RUNNER_TARGET_POINTS"))