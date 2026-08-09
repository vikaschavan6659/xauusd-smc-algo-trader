import json
import time
import requests

URL = "http://127.0.0.1:5000/webhook"

payload = {
    "symbol": "XAUUSD",
    "direction": "BUY",
    "ob_high": 4050.0,
    "ob_low": 4048.0
}

print("=" * 60)
print("WAITING FOR WEBHOOK SERVER")
print("=" * 60)

for attempt in range(20):
    try:
        response = requests.get("http://127.0.0.1:5000/", timeout=1)
        if response.status_code < 500:
            print("Server is ready.")
            break
    except requests.RequestException:
        time.sleep(1)
else:
    raise RuntimeError("Webhook server did not start in time.")

print("\n" + "=" * 60)
print("SENDING WEBHOOK")
print("=" * 60)

print(json.dumps(payload, indent=4))

response = requests.post(URL, json=payload, timeout=10)

print()
print("=" * 60)
print("SERVER RESPONSE")
print("=" * 60)

print("Status Code :", response.status_code)

try:
    print(json.dumps(response.json(), indent=4))
except Exception:
    print(response.text)