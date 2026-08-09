import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.mt5.connection import MT5Connection
from app.mt5.symbol import SymbolService

if MT5Connection.initialize():

    print("CONNECTED")

    info = SymbolService.get_symbol_info("XAUUSDm")

    print(info)