from app.db.connection import connect
from app.orders import service as orders
from app.payments.provider import PayGate

gateway = PayGate()


def pay_order(order_id: int, card_token: str) -> dict:
    order = orders.get_order(order_id)
    if order is None:
        raise ValueError(f"Unknown order {order_id}")
    if order.status != "pending":
        raise ValueError(f"Order {order_id} is already {order.status}")

    charge_id = gateway.charge(card_token, order.total_cents, reference=f"order-{order_id}")
    with connect() as conn:
        conn.execute(
            "INSERT INTO payments (order_id, charge_id, amount_cents) VALUES (?, ?, ?)",
            (order_id, charge_id, order.total_cents),
        )
    orders.mark_paid(order_id)
    return {"order_id": order_id, "charge_id": charge_id, "amount_cents": order.total_cents}
