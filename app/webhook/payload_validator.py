class PayloadValidator:

    REQUIRED_FIELDS = [
        "symbol",
        "direction",
        "ob_high",
        "ob_low"
    ]

    @staticmethod
    def validate(data):

        if data is None:
            raise Exception("Payload cannot be empty")

        for field in PayloadValidator.REQUIRED_FIELDS:

            if field not in data:
                raise Exception(f"{field} is missing")

        if data["direction"] not in ["BUY", "SELL"]:
            raise Exception("Invalid Direction")

        if data["ob_high"] <= data["ob_low"]:
            raise Exception(
                "ob_high must be greater than ob_low"
            )

        return True