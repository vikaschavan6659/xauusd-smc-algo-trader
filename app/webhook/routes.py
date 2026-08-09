from flask import Blueprint, request, jsonify

from app.webhook.payload_validator import PayloadValidator
from app.webhook.signal_factory import SignalFactory

from app.services.trade_execution_service import TradeExecutionService

webhook_bp = Blueprint("webhook", __name__)


@webhook_bp.route("/webhook", methods=["POST"])
def webhook():

    try:

        ####################################################
        # STEP 1
        ####################################################

        data = request.get_json()

        if data is None:
            return jsonify({
                "success": False,
                "message": "Request body is empty."
            }), 400

        ####################################################
        # STEP 2
        ####################################################

        PayloadValidator.validate(data)

        ####################################################
        # STEP 3
        # Create Order Block Model
        ####################################################

        order_block = SignalFactory.create(data)

        ####################################################
        # STEP 4
        # Execute Complete Trading Flow
        ####################################################

        result = TradeExecutionService.execute(
            order_block
        )

        ####################################################
        # STEP 5
        ####################################################

        if result.success:

            return jsonify({
                "success": True,
                "signal_id": result.signal_id,
                "orders": len(result.orders),
                "message": "Trade executed successfully."
            }), 200

        return jsonify({
            "success": False,
            "signal_id": result.signal_id,
            "errors": result.errors
        }), 400

    except Exception as ex:

        return jsonify({
            "success": False,
            "message": str(ex)
        }), 500