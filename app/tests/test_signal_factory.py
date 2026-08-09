from webhook.signal_factory import SignalFactory

payload = {
    "symbol": "XAUUSDm",
    "direction": "BUY",
    "ob_high": 4050.0,
    "ob_low": 4048.0
}

signal = SignalFactory.create(payload)

print()

print("Generated Signal")

print(signal)