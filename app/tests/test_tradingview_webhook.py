import requests
import json
import time


WEBHOOK_URL = "https://crewmate-motivator-debating.ngrok-free.dev/webhook"


def send_signal(symbol, direction, ob_high, ob_low):

    payload = {
        "symbol": symbol,
        "direction": direction,
        "ob_high": ob_high,
        "ob_low": ob_low
    }

    print("=" * 60)
    print("TRADINGVIEW SIMULATOR")
    print("=" * 60)

    print("Sending payload:")
    print(json.dumps(payload, indent=4))

    print()
    print("Webhook URL:")
    print(WEBHOOK_URL)

    try:

        response = requests.post(
            WEBHOOK_URL,
            json=payload,
            timeout=30
        )

        print()
        print("=" * 60)
        print("SERVER RESPONSE")
        print("=" * 60)

        print("Status Code :", response.status_code)

        try:
            print(
                json.dumps(
                    response.json(),
                    indent=4
                )
            )

        except Exception:
            print(response.text)

    except requests.exceptions.RequestException as ex:

        print()
        print("=" * 60)
        print("WEBHOOK ERROR")
        print("=" * 60)

        print(ex)


if __name__ == "__main__":

    print()
    print("=" * 60)
    print("WAITING FOR WEBHOOK SERVER")
    print("=" * 60)

    time.sleep(2)

    send_signal(
        symbol="XAUUSD",
        direction="BUY",
        ob_high=4050.0,
        ob_low=4048.0
    )