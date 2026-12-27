import json

CONTRACT = {
    "reasoning": "string",
    "customer_name": "string or null",
    "product": "string or null",
    "issue_type": ["billing", "technical", "cancellation", "other"],
    "urgency": ["urgent", "normal", "low"],
    "refund_requested": "boolean",
    "amount_inr": "number or null"
}


def build_prompt(message, feedback=""):
    return (
        "Extract customer support information. "
        "Return only a valid JSON object matching this contract.\n"
        f"CONTRACT: {json.dumps(CONTRACT)}\n"
        f"{feedback}\n"
        f"MESSAGE: {message}"
    )


def validate_response(response):
    try:
        data = json.loads(response)

        if not isinstance(data, dict):
            return False

        for key in CONTRACT:
            if key not in data:
                return False

        if not isinstance(data["reasoning"], str):
            return False

        if data["customer_name"] is not None and not isinstance(data["customer_name"], str):
            return False

        if data["product"] is not None and not isinstance(data["product"], str):
            return False

        if data["issue_type"] not in CONTRACT["issue_type"]:
            return False

        if data["urgency"] not in CONTRACT["urgency"]:
            return False

        if not isinstance(data["refund_requested"], bool):
            return False

        amount = data["amount_inr"]
        if amount is not None and (
            isinstance(amount, bool) or not isinstance(amount, (int, float))
        ):
            return False

        return True

    except (json.JSONDecodeError, TypeError):
        return False