from app.webhook.models.trade_signal import TradeSignal


class TradeService:

    @staticmethod
    def process_trade(signal: TradeSignal):
        print("=" * 50)
        print("Trade Signal Received")
        print(signal)
        print("=" * 50)

        # MT5 logic will be added here later.