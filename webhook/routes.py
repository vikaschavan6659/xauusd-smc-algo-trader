from flask import Blueprint, request, jsonify

from models.trade_signal import TradeSignal
from services.trade_service import TradeService

webhook_bp = Blueprint("webhook", __name__)


@webhook_bp.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    required_fields = ["symbol", "direction", "entry", "sl", "tp"]

    for field in required_fields:
        if field not in data:
            return jsonify({
                "status": "error",
                "message": f"Missing field: {field}"
            }), 400

    signal = TradeSignal(
        symbol=data["symbol"],
        direction=data["direction"],
        entry=data["entry"],
        sl=data["sl"],
        tp=data["tp"]
    )

    OrderValidator.validate(signal)

    print("Validation Successful")

    return jsonify({
        "status": "success"
    }), 200

    