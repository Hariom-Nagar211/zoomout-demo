import json
import os
import urllib.request

PAYGATE_URL = os.environ.get("PAYGATE_URL", "https://api.paygate.example/v1")


class PayGate:
    """Client for the card payment provider."""

    def __init__(self, api_key: str | None = None) -> None:
        self.api_key = api_key or os.environ.get("PAYGATE_KEY", "test-key")

    def charge(self, card_token: str, amount_cents: int, reference: str) -> str:
        body = {"source": card_token, "amount": amount_cents, "currency": "usd", "reference": reference}
        return self._post("/charges", body)["id"]

    def _post(self, path: str, body: dict) -> dict:
        req = urllib.request.Request(
            PAYGATE_URL + path,
            data=json.dumps(body).encode(),
            headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=10) as res:
            return json.loads(res.read())
