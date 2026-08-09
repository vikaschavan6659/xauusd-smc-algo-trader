import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from flask import Flask

from app.webhook.routes import webhook_bp
from app.mt5.connection import MT5Connection


app = Flask(__name__)

app.register_blueprint(webhook_bp)


if __name__ == "__main__":

    print("=" * 60)
    print("STARTING XAUUSD SMC ALGO BOT")
    print("=" * 60)

    if not MT5Connection.initialize():
        raise Exception("Unable to connect to MetaTrader 5.")

    print("Starting Flask Server...")
    print()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )