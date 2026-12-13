from fastapi.testclient import TestClient

from app.main import app
from app.payments import service


def test_paying_marks_the_order_paid(monkeypatch):
    monkeypatch.setattr(service.gateway, "charge", lambda token, amount, reference: "ch_test")
    with TestClient(app) as client:
        order = client.post("/api/orders", json={"items": [{"product_id": 2, "quantity": 1}]}).json()
        res = client.post("/api/payments", json={"order_id": order["id"], "card_token": "tok_visa"})
        assert res.status_code == 201
        assert client.get(f"/api/orders/{order['id']}").json()["status"] == "paid"
