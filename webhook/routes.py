from flask import Blueprint, request, jsonify

webhook_bp = Blueprint("webhook", __name__)


@webhook_bp.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json()

    print("=" * 50)
    print("Webhook Received")
    print(data)
    print("=" * 50)

    return jsonify({
        "status": "success",
        "message": "Webhook received"
    }), 200