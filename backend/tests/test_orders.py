from fastapi.testclient import TestClient

from app.main import app


def test_create_order_totals_the_lines():
    with TestClient(app) as client:
        res = client.post("/api/orders", json={"items": [{"product_id": 1, "quantity": 2}]})
        assert res.status_code == 201
        order = res.json()
        assert order["status"] == "pending"
        assert order["total_cents"] == 2 * order["lines"][0]["price_cents"]


def test_unknown_order_is_404():
    with TestClient(app) as client:
        assert client.get("/api/orders/99999").status_code == 404
